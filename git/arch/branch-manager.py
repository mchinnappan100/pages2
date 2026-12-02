#!/usr/bin/env python3
"""
branch-manager.py
-----------------
Two modes:

  --export   Scan all branches in a git repo, collect last-updated and
             approximate creation dates, write an XLSX for review.
             Mark "Y" in the "Delete?" column, then run --delete.

  --delete   Read a previously exported XLSX, find rows marked "Y" in
             "Delete?" and delete those remote branches one by one,
             asking for confirmation before each.

Usage:
  python3 branch-manager.py --export  --repo /path/to/repo [--out branches.xlsx] [--filter <glob>]
  python3 branch-manager.py --delete  --repo /path/to/repo --file branches.xlsx [--dry-run]
"""

import argparse
import subprocess
import sys
import os
from datetime import datetime, timezone

try:
    import openpyxl
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.formatting.rule import ColorScaleRule
except ImportError:
    sys.exit("openpyxl is required:  pip install openpyxl")

# ── Colours ───────────────────────────────────────────────────────────────────

HEADER_FILL   = PatternFill("solid", fgColor="2C4A7C")
HEADER_FONT   = Font(bold=True, color="FFFFFF", size=11)
ALT_FILL      = PatternFill("solid", fgColor="F4F6F9")
RED_FILL      = PatternFill("solid", fgColor="FDDEDE")
ORANGE_FILL   = PatternFill("solid", fgColor="FEF0E0")
GREEN_FILL    = PatternFill("solid", fgColor="E6F7EC")
YELLOW_FILL   = PatternFill("solid", fgColor="FFFDE0")
DELETE_FILL   = PatternFill("solid", fgColor="C0392B")
DELETE_FONT   = Font(bold=True, color="FFFFFF")
THIN          = Side(style="thin", color="DEE2E8")
BORDER        = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER        = Alignment(horizontal="center", vertical="center")
LEFT          = Alignment(horizontal="left",   vertical="center", wrap_text=False)

# ── Git helpers ───────────────────────────────────────────────────────────────

def git(repo, *args, timeout=20):
    """Run a git command and return stdout as a string."""
    result = subprocess.run(
        ["git", "-C", repo] + list(args),
        capture_output=True, text=True, timeout=timeout
    )
    return result.stdout.strip()


def get_all_branches(repo, filter_pattern=None):
    """
    Return list of dicts with branch metadata using a single
    `git for-each-ref` call — fast even on repos with 20k+ branches.
    """
    fmt = "%(refname:short)|%(creatordate:iso)|%(authorname)|%(subject)|%(objectname:short)"
    raw = git(repo, "for-each-ref", "--sort=-creatordate",
              f"--format={fmt}", "refs/remotes/origin/", timeout=120)

    branches = []
    now = datetime.now(timezone.utc)

    for line in raw.splitlines():
        parts = line.split("|", 4)
        if len(parts) < 5:
            continue

        ref, date_str, author, subject, sha = parts
        name = ref.removeprefix("origin/")

        # Skip the HEAD pointer
        if name == "HEAD":
            continue

        # Optional glob filter
        if filter_pattern:
            import fnmatch
            if not fnmatch.fnmatch(name, filter_pattern):
                continue

        last_updated = None
        days_old = None
        try:
            last_updated = datetime.fromisoformat(date_str.strip())
            if last_updated.tzinfo is None:
                last_updated = last_updated.replace(tzinfo=timezone.utc)
            days_old = (now - last_updated).days
        except ValueError:
            pass

        branches.append({
            "name":         name,
            "last_updated": last_updated,
            "days_old":     days_old,
            "author":       author.strip(),
            "last_message": subject.strip()[:80],
            "sha":          sha.strip(),
        })

    return branches


def get_creation_date(repo, branch, base="origin/main", timeout=10):
    """
    Approximate creation date = date of the first commit on the branch
    that is not reachable from base.  Returns None if the branch is
    identical to base or the command times out.
    """
    try:
        raw = git(repo, "log", "--reverse", "--format=%ci",
                  f"origin/{branch}", f"^{base}", "--",
                  timeout=timeout)
        first_line = raw.splitlines()[0].strip() if raw else ""
        if first_line:
            dt = datetime.fromisoformat(first_line)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt
    except Exception:
        pass
    return None

# ── XLSX export ───────────────────────────────────────────────────────────────

COLUMNS = [
    ("Branch Name",        45),
    ("Last Updated",       20),
    ("Days Since Update",  18),
    ("Approx. Created",    20),
    ("Last Author",        24),
    ("Last Commit",        50),
    ("SHA",                12),
    ("Delete?",             9),
    ("Notes",              30),
]


def age_fill(days):
    if days is None:    return None
    if days > 365:      return RED_FILL
    if days > 180:      return ORANGE_FILL
    if days > 90:       return YELLOW_FILL
    return None


def export_xlsx(repo, out_path, filter_pattern=None, with_creation=False):
    print(f"Collecting branches from: {repo}")
    branches = get_all_branches(repo, filter_pattern)
    total = len(branches)
    print(f"Found {total} branch(es).")

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Branches"
    ws.freeze_panes = "A2"

    # ── Header row ──
    for col_idx, (col_name, col_width) in enumerate(COLUMNS, start=1):
        cell = ws.cell(row=1, column=col_idx, value=col_name)
        cell.fill   = HEADER_FILL
        cell.font   = HEADER_FONT
        cell.border = BORDER
        cell.alignment = CENTER
        ws.column_dimensions[get_column_letter(col_idx)].width = col_width

    ws.row_dimensions[1].height = 22

    # ── Data rows ──
    for row_idx, b in enumerate(branches, start=2):
        alt = (row_idx % 2 == 0)

        created = None
        if with_creation:
            if (row_idx - 2) % 50 == 0:
                print(f"  Computing creation dates … {row_idx - 2}/{total}", end="\r")
            created = get_creation_date(repo, b["name"])

        days = b["days_old"]
        fill = age_fill(days) or (ALT_FILL if alt else None)

        values = [
            b["name"],
            b["last_updated"].strftime("%Y-%m-%d %H:%M") if b["last_updated"] else "",
            days if days is not None else "",
            created.strftime("%Y-%m-%d") if created else "",
            b["author"],
            b["last_message"],
            b["sha"],
            "",   # Delete? — user fills this in
            "",   # Notes
        ]

        for col_idx, val in enumerate(values, start=1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.border = BORDER
            cell.alignment = LEFT
            if fill:
                cell.fill = fill
            if col_idx in (2, 4):   # date columns
                cell.alignment = CENTER
            if col_idx == 3:        # days column
                cell.alignment = CENTER

    if with_creation:
        print()

    # ── Legend sheet ──
    ls = wb.create_sheet("Legend")
    legend = [
        ("Colour",        "Meaning"),
        ("Red",           "Branch not updated in > 365 days"),
        ("Orange",        "Branch not updated in 181–365 days"),
        ("Yellow",        "Branch not updated in 91–180 days"),
        ("(no colour)",   "Branch updated within 90 days"),
        ("",              ""),
        ("Delete? column","Enter  Y  to flag a branch for deletion"),
        ("",              "Then re-run:  python3 branch-manager.py --delete --repo <path> --file <xlsx>"),
    ]
    for r, (k, v) in enumerate(legend, start=1):
        ls.cell(row=r, column=1, value=k).font = Font(bold=True)
        ls.cell(row=r, column=2, value=v)
    ls.column_dimensions["A"].width = 22
    ls.column_dimensions["B"].width = 70

    wb.save(out_path)
    print(f"\nReport written: {out_path}")
    print(f"  Columns: {', '.join(c[0] for c in COLUMNS)}")
    print(f"  Fill in 'Y' under 'Delete?' for branches to remove, then run --delete.")


# ── XLSX delete mode ──────────────────────────────────────────────────────────

def delete_branches(repo, xlsx_path, dry_run=False):
    if not os.path.exists(xlsx_path):
        sys.exit(f"File not found: {xlsx_path}")

    wb = openpyxl.load_workbook(xlsx_path)
    ws = wb.active

    # Find the header row to locate "Branch Name" and "Delete?" columns
    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    try:
        branch_col = headers.index("Branch Name") + 1
        delete_col = headers.index("Delete?") + 1
    except ValueError:
        sys.exit("Could not find 'Branch Name' or 'Delete?' columns in the sheet.")

    flagged = []
    for row in ws.iter_rows(min_row=2, values_only=False):
        branch_cell = row[branch_col - 1]
        delete_cell = row[delete_col - 1]
        name = branch_cell.value
        flag = str(delete_cell.value or "").strip().upper()
        if name and flag == "Y":
            flagged.append(name)

    if not flagged:
        print("No branches flagged for deletion (no 'Y' found in Delete? column).")
        return

    mode = "[DRY-RUN] " if dry_run else ""
    print(f"\n{mode}Branches flagged for deletion: {len(flagged)}\n")

    deleted = []
    skipped = []

    for branch in flagged:
        print(f"  Branch: \033[1m{branch}\033[0m")

        # Show last commit info
        info = git(repo, "log", "-1",
                   "--format=  Last commit: %ci  |  %an  |  %s",
                   f"origin/{branch}")
        if info:
            print(info)

        if dry_run:
            print("  \033[33m[dry-run] Would delete — skipping\033[0m\n")
            skipped.append(branch)
            continue

        try:
            answer = input("  Delete this branch? [y/N]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nAborted.")
            break

        if answer == "y":
            try:
                subprocess.run(
                    ["git", "-C", repo, "push", "origin", "--delete", branch],
                    check=True, capture_output=True, text=True
                )
                print(f"  \033[32m✓ Deleted\033[0m\n")
                deleted.append(branch)

                # Mark the cell green in the XLSX
                for row in ws.iter_rows(min_row=2):
                    if row[branch_col - 1].value == branch:
                        for cell in row:
                            cell.fill = GREEN_FILL
                        row[delete_col - 1].value = "DELETED"
                        row[delete_col - 1].font  = Font(bold=True, color="27AE60")
                        break

            except subprocess.CalledProcessError as e:
                print(f"  \033[31m✗ Failed: {e.stderr.strip()}\033[0m\n")
                skipped.append(branch)
        else:
            print(f"  Skipped.\n")
            skipped.append(branch)

    # Save XLSX with deletion status updates
    if not dry_run and (deleted or skipped):
        wb.save(xlsx_path)
        print(f"XLSX updated: {xlsx_path}")

    print(f"\nSummary:  deleted={len(deleted)}  skipped/kept={len(skipped)}")
    if deleted:
        print("  Deleted: " + ", ".join(deleted))


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Git branch inventory and cleanup tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export", action="store_true",
                      help="Scan branches and export to XLSX")
    mode.add_argument("--delete", action="store_true",
                      help="Read XLSX and delete branches marked Y")

    parser.add_argument("--repo",   required=True,
                        help="Path to the git repository")
    parser.add_argument("--out",    default="branches.xlsx",
                        help="Output XLSX path (--export mode, default: branches.xlsx)")
    parser.add_argument("--file",
                        help="XLSX file to read (--delete mode)")
    parser.add_argument("--filter",
                        help="Glob pattern to filter branch names, e.g. 'feature/*'")
    parser.add_argument("--with-creation", action="store_true",
                        help="Compute approximate branch creation date (slower)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Preview deletions without executing them")

    args = parser.parse_args()

    if not os.path.isdir(args.repo):
        sys.exit(f"Repo path not found: {args.repo}")

    if args.export:
        export_xlsx(args.repo, args.out,
                    filter_pattern=args.filter,
                    with_creation=args.with_creation)

    elif args.delete:
        if not args.file:
            sys.exit("--delete requires --file <xlsx>")
        delete_branches(args.repo, args.file, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
