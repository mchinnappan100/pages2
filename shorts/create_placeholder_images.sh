#!/bin/bash
# Usage: ./create_placeholder_images.sh <filenames.txt> <output_dir>
# Example: ./create_placeholder_images.sh unix_image_filenames.txt unix_scene_cards_16x9

if [ -z "$1" ]; then
  echo "Usage: $0 <filenames.txt> [output_dir]"
  echo ""
  echo "Available filename lists:"
  ls *.txt 2>/dev/null | sed 's/^/  /'
  exit 1
fi

TXT="$1"
DIR="${2:-.}"   # default to current directory if no second arg

if [ ! -f "$TXT" ]; then
  echo "Error: '$TXT' not found."
  exit 1
fi

mkdir -p "$DIR"

COUNT=0
while IFS= read -r filename || [ -n "$filename" ]; do
  # Skip blank lines
  [ -z "$filename" ] && continue
  touch "$DIR/$filename"
  echo "  created: $DIR/$filename"
  COUNT=$((COUNT + 1))
done < "$TXT"

echo ""
echo "Done. $COUNT placeholder files created in '$DIR'."
