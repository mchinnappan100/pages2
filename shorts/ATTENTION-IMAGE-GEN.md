# ATTENTION-IMAGE-GEN — Image Filenames for "Attention Is All You Need" Lecture
## Format: 16:9 Video  ·  1920 × 1080 px

Place all finished images in:
```
docker_scene_cards_16x9/   ← reuse this folder, or create:
attention_scene_cards_16x9/
```

> **Important:** filenames must be sorted alphabetically so the Short Audio Studio
> auto-assigns them to scenes in order. Keep the `NN_` number prefix exactly as shown.

---

## Required Image Files (13 total)

| # | Filename | Scene | What to show |
|---|---|---|---|
| 0 | `00_hook_16x9.png` | Hook | The original paper title page or a dramatic visual of the Transformer replacing older architectures — a glowing neural network replacing an RNN chain |
| 1 | `01_rnn_problem_16x9.png` | The Problem | Sequential tokens processing one-by-one; a bottleneck or chain with one broken link; long arrows struggling to reach distant words |
| 2 | `02_attention_intuition_16x9.png` | What is Attention? | A sentence where certain words glow and draw connecting arcs to the word being translated; spotlight on key tokens |
| 3 | `03_scaled_dot_product_16x9.png` | Scaled Dot-Product Attention | The Q-K-V diagram from the paper (Figure 2 left); matrices Q, K, V with dot product, scale, softmax, and weighted sum arrows |
| 4 | `04_multihead_attention_16x9.png` | Multi-Head Attention | Multiple parallel attention heads (8 columns) each focusing on different word relationships; Figure 2 right from the paper |
| 5 | `05_positional_encoding_16x9.png` | Positional Encoding | Sine and cosine wave patterns visualized as a heatmap of the positional encoding matrix; tokens with position tags 1, 2, 3 … N |
| 6 | `06_architecture_16x9.png` | Full Architecture | The complete Transformer encoder-decoder diagram (Figure 1 from the paper) with encoder stack on left, decoder stack on right |
| 7 | `07_encoder_16x9.png` | Encoder Detail | A single encoder layer zoomed in: input → multi-head self-attention → Add & Norm → feed-forward → Add & Norm → output; 6 stacked copies |
| 8 | `08_decoder_16x9.png` | Decoder Detail | A single decoder layer: masked self-attention → Add & Norm → cross-attention (connecting to encoder output) → Add & Norm → feed-forward → Add & Norm |
| 9 | `09_training_16x9.png` | Training Setup | 8 GPU cluster, learning rate warmup curve graph, Adam optimizer diagram, WMT dataset logo, label smoothing bar chart |
| 10 | `10_results_16x9.png` | Results | BLEU score comparison bar chart: Transformer vs prior models on EN-DE and EN-FR; training time comparison (3.5 days vs weeks) |
| 11 | `11_impact_16x9.png` | Impact | Timeline or family tree: Transformer (2017) → BERT (2018) → GPT-2 (2019) → GPT-3 (2020) → ViT · AlphaFold2 · DALL-E · Claude · Gemini |
| 12 | `12_cta_16x9.png` | Call to Action | A developer reading the paper with the arXiv URL visible; or the paper cover overlaid on a glowing Transformer architecture diagram |

---

## Folder Structure

```
attention_scene_cards_16x9/
├── 00_hook_16x9.png
├── 01_rnn_problem_16x9.png
├── 02_attention_intuition_16x9.png
├── 03_scaled_dot_product_16x9.png
├── 04_multihead_attention_16x9.png
├── 05_positional_encoding_16x9.png
├── 06_architecture_16x9.png
├── 07_encoder_16x9.png
├── 08_decoder_16x9.png
├── 09_training_16x9.png
├── 10_results_16x9.png
├── 11_impact_16x9.png
└── 12_cta_16x9.png
```

---

## Style Recommendation

| Property | Value |
|---|---|
| Dimensions | 1920 × 1080 px |
| Background | Deep navy `#05050f` or `#0a0e1a` |
| Primary accent | Warm gold / amber `#f5c842` (attention = focus = spotlight) |
| Secondary accent | Cyan `#22d3ee` (data flow) |
| Text color | Off-white `#f0f4ff` |
| Diagram style | Clean technical illustration, light glow on connections |
| Font (if any) | Inter, DM Sans, or Source Code Pro for code/math |

---

## Usage in Short Audio Studio

1. Load **`attention-all-you-need.md`** into the studio editor
2. Click **▶ Load Scenes**
3. Select **🖥 Video 16:9** format
4. Select **🖼 Image + Audio** layout
5. Check **🖼 Auto-embed images** → click **📂 Select folder…**
6. Select the `attention_scene_cards_16x9/` folder
7. Studio sorts by filename → `00_hook_16x9.png` → Scene 0, `12_cta_16x9.png` → Scene 12
8. Generate audio for each scene and record the video

---

## Paper Reference

> Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017).
> **Attention Is All You Need.** *Advances in Neural Information Processing Systems*, 30.
> arXiv: 1706.03762
