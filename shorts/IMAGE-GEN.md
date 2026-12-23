# IMAGE-GEN — AI Image Generation Prompt Guide
## Docker Mastery Lecture · Scene Cards

Use this file with any AI image-generation agent (DALL·E 3, Midjourney, Flux, Stable Diffusion, Ideogram, etc.).
Each section gives you the **exact filename**, **aspect ratio**, and a **ready-to-paste prompt**.

---

## Global Style Specification

Apply the following style to **every image** unless a scene overrides it.

```
Style: dark tech illustration, deep navy background (#0a0e1a),
vibrant neon accent colors, clean flat + subtle 3-D depth,
Docker blue (#2496ed) as primary brand color,
glowing edge highlights, subtle star-field background,
minimalist sans-serif typography where text is included,
16-bit pixel-art details optional, cinematic lighting,
high contrast, 4K sharp.
No watermarks. No borders. No white backgrounds.
```

---

## Output Formats

| Format | Dimensions | Folder |
|---|---|---|
| **9:16 vertical** (Shorts / Reels) | 1080 × 1920 px | `docker_scene_cards/` |
| **16:9 landscape** (Lecture / YouTube) | 1920 × 1080 px | `docker_scene_cards_16x9/` |

Generate **both** formats for each scene using the same prompt.
Append `--ar 9:16` for vertical, `--ar 16:9` for landscape (Midjourney syntax).
For DALL·E / Flux specify `size: 1024x1792` (9:16) or `1792x1024` (16:9).

---

## Scene Prompts

### Scene 00 — Hook
**Filenames:** `00_hook.png` · `00_hook_16x9.png`
**Accent color:** Docker Blue `#2496ed`

```
A majestic Docker whale logo glowing in neon blue against a deep space background.
Cargo containers stacked inside the whale's belly, each container a different color
representing isolated app services. Stars and nebula in background.
Text overlay area at bottom left: "MASTERING DOCKER — Build, Ship & Run Anywhere".
Dark navy (#0a0e1a) background. Cinematic wide shot. Hyperrealistic glow effects.
```

---

### Scene 01 — The Problem
**Filenames:** `01_problem.png` · `01_problem_16x9.png`
**Accent color:** Red `#e53e3e`

```
A frustrated developer in front of three different screens showing error messages.
Left screen: works fine (green checkmark). Middle and right screens: red error crashes.
Laptop stickers show Python, Node.js, Java logos. Dark office environment.
Neon red warning signs. Floating text: "Works on MY machine!".
Chaotic dependency packages floating around like asteroids. Dark navy background.
```

---

### Scene 02 — What is a Container?
**Filenames:** `02_container.png` · `02_container_16x9.png`
**Accent color:** Teal `#38b2ac`

```
Side-by-side diagram: left side shows a heavy Virtual Machine with full OS layers
stacked like floors in a building (gray, heavy, slow). Right side shows lightweight
Docker containers as sleek glass pods sharing one thin kernel layer.
Containers glow teal. VMs are dull gray. Labels: "VM" and "Container".
Minimalist tech illustration, dark navy background, neon teal accent lines.
```

---

### Scene 03 — Docker Architecture
**Filenames:** `03_architecture.png` · `03_architecture_16x9.png`
**Accent color:** Purple `#805ad5`

```
Clean architecture diagram: Docker CLI terminal on the left sending commands via
glowing purple arrows to a central Docker Daemon server (depicted as a blue engine).
Daemon connects to: a stack of layered Images on the right, running Containers below,
and a cloud Registry (Docker Hub logo) at the top. Dark background, purple neon flow
lines connecting each component. Labels: CLI, Daemon, Image, Container, Registry.
```

---

### Scene 04 — Images and Layers
**Filenames:** `04_images.png` · `04_images_16x9.png`
**Accent color:** Amber `#d69e2e`

```
A tall tower of glowing amber translucent layers, each labeled: "OS base", "Runtime",
"Dependencies", "App code". Each layer is a semi-transparent floating panel.
Below the tower: a lock icon labeled "Read-Only". A cache symbol glows beside layers
that haven't changed. Like a cross-section of a neon sandwich viewed from the side.
Dark navy background, amber and gold glow, minimalist flat illustration.
```

---

### Scene 05 — Dockerfile
**Filenames:** `05_dockerfile.png` · `05_dockerfile_16x9.png`
**Accent color:** Green `#38a169`

```
A glowing code editor window open on a dark screen showing a Dockerfile with
syntax highlighting. Key instructions highlighted in green neon: FROM, RUN, COPY,
WORKDIR, EXPOSE, CMD. Each line has a small icon beside it (base image icon,
terminal icon, folder icon, port icon). Background has faint Docker whale watermark.
Cinematic close-up of a developer's hands on keyboard. Green neon glow.
```

---

### Scene 06 — Essential Commands
**Filenames:** `06_commands.png` · `06_commands_16x9.png`
**Accent color:** Docker Blue `#2496ed`

```
A dark terminal window with glowing blue text showing Docker CLI commands:
"docker build -t myapp .", "docker run -p 8080:80 myapp", "docker ps",
"docker stop", "docker logs". Each command has a neon blue underline highlight.
Terminal cursor blinking. Matrix-style faint code rain in background.
Keyboard shortcuts and icons beside each command. Dark navy background.
```

---

### Scene 07 — Volumes
**Filenames:** `07_volumes.png` · `07_volumes_16x9.png`
**Accent color:** Orange `#e67e22`

```
A container (glass cylinder) on the left labeled "ephemeral" with a ghost-like
dissolving effect. On the right, a glowing orange hard-drive cylinder labeled
"Named Volume" connected to the container by a thick orange pipeline.
Below: a bind mount showing a laptop folder icon connected to a folder inside
the container. Labels: "data persists", "bind mount", "named volume".
Dark background, orange neon, minimalist 3-D flat illustration.
```

---

### Scene 08 — Networking
**Filenames:** `08_networking.png` · `08_networking_16x9.png`
**Accent color:** Blue `#3182ce`

```
Three Docker containers depicted as glowing blue pods floating inside a network
bubble labeled "bridge network". Neon blue data-flow lines connect them.
One container has a port tunnel glowing from port 80 inside to port 8080 outside
the bubble, labeled "-p 8080:80". Outside the bubble: a browser and a user icon.
Dark navy background, blue neon network lines, clean flat illustration.
```

---

### Scene 09 — Docker Compose
**Filenames:** `09_compose.png` · `09_compose_16x9.png`
**Accent color:** Cyan `#00b5d8`

```
A YAML file panel (docker-compose.yml) glowing in cyan on the left.
On the right, three service pods rising up together like a rocket launch:
one labeled "web", one "db" (Postgres elephant logo), one "cache" (Redis logo).
They are connected by cyan neon lines. A single terminal command glows below:
"docker compose up". Dark background, cyan and white accents, tech illustration.
```

---

### Scene 10 — Registries
**Filenames:** `10_registry.png` · `10_registry_16x9.png`
**Accent color:** Violet `#9f7aea`

```
A glowing cloud vault labeled "Docker Hub" at the center with violet neon aura.
Three cloud provider logos orbit around it: AWS (orange), GCP (blue), Azure (teal).
Neon arrows show "docker push" going up into the cloud and "docker pull" coming down.
Version tags float beside images: v1.0, v2.1, latest. Dark background, violet glow.
```

---

### Scene 11 — Best Practices
**Filenames:** `11_bestpractices.png` · `11_bestpractices_16x9.png`
**Accent color:** Coral `#f56565`

```
A checklist on a dark glowing panel with four items, each with a coral neon checkmark:
1. "Non-root user" — icon of a person with a shield.
2. "Multi-stage build" — icon of two stacked layers, one slim.
3. "No secrets in image" — icon of a crossed-out lock.
4. "Resource limits" — icon of a CPU gauge.
Background: subtle red warning glow that transitions to green as checklist completes.
Flat illustration, coral and green accents, dark navy background.
```

---

### Scene 12 — Call to Action
**Filenames:** `12_cta.png` · `12_cta_16x9.png`
**Accent color:** Mint Green `#48bb78`

```
A developer confidently launching a rocket made of Docker containers into space.
The rocket trail spells "docker compose up" in glowing mint text.
Stars and nebula in the background. Earth visible below.
Four milestone flags on the rocket: "Containerised", "Pushed to Hub",
"Compose ready", "Production deployed". Triumphant, inspiring mood.
Dark space background, mint green and gold neon, cinematic wide shot.
```

---

## Batch Generation Instructions for AI Agents

```
TASK: Generate 26 scene card images for the Docker Mastery lecture series.

For EACH scene listed below, generate TWO images:
  1. Vertical  9:16  → 1080×1920 px  → save as  docker_scene_cards/{filename}.png
  2. Landscape 16:9  → 1920×1080 px  → save as  docker_scene_cards_16x9/{filename}_16x9.png

Apply the GLOBAL STYLE to every image:
  - Dark navy background #0a0e1a
  - Docker Blue #2496ed as primary brand color
  - Neon glow effects, star-field background
  - Clean tech illustration, no watermarks, no white backgrounds

SCENES (filename_base | accent_color | one-line subject):
  00_hook           | #2496ed | Docker whale with cargo containers in space
  01_problem        | #e53e3e | Developer screaming "works on my machine"
  02_container      | #38b2ac | Container vs VM side-by-side diagram
  03_architecture   | #805ad5 | CLI → Daemon → Images/Containers/Registry flow
  04_images         | #d69e2e | Layered image tower, cached layers glowing amber
  05_dockerfile     | #38a169 | Dockerfile open in a glowing code editor
  06_commands       | #2496ed | Dark terminal with neon blue Docker CLI commands
  07_volumes        | #e67e22 | Ephemeral container connected to persistent volume
  08_networking     | #3182ce | Containers in a bridge network with port tunnels
  09_compose        | #00b5d8 | YAML file launching web + db + cache pods together
  10_registry       | #9f7aea | Docker Hub cloud vault with push/pull arrows
  11_bestpractices  | #f56565 | Glowing checklist: non-root, multi-stage, no secrets
  12_cta            | #48bb78 | Developer launching a Docker container rocket to space

Use the detailed per-scene prompts in this file for maximum quality.
Name files exactly as shown — the Short Audio Studio auto-assigns images
by sorting filenames alphabetically, so the numbering prefix must be correct.
```

---

## Notes

- **Filename prefix matters**: the Short Audio Studio sorts images by filename and assigns
  them to scenes in order. Keep the `00_`, `01_`, … prefix exactly as shown.
- **9:16 folder** (`docker_scene_cards/`) is used in the **Shorts / Reels** layout.
- **16:9 folder** (`docker_scene_cards_16x9/`) is used in the **Video / Lecture** layout.
- If an AI agent generates images with a different naming convention, rename them to match
  the pattern `NN_slug.png` before loading them in the studio.
- Text overlays in prompts are optional — the studio renders its own text on top.
  If the AI adds text, it may overlap. Consider prompting with `no text overlay` if needed.
