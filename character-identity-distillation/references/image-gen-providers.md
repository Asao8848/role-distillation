# Image Generation Providers — Quick Reference for Character Distillation

> **For:** any agent doing Phase 3 (visual anchors) or Phase 4 (tier previews / scene renders) of a character distillation project. Helps pick the right image-gen provider and craft prompts that lock subject consistency.
>
> **Source basis:** Hermes built-in `image_gen` providers (FAL, OpenAI, xAI, krea, openai-codex), MiniMax CN (`image-01` / `image-01-live`), as surveyed 2026-06-12 for the example-project project. MiniMax CN key + endpoint details below.
>
> **Last updated:** 2026-06-16 (added Grsai/gpt-image-2 as primary backend)

---

## When to use which provider

| Provider | Cost | Best for | Lock-subject support | Chinese quality |
|---|---|---|---|---|
| **Grsai `gpt-image-2`** | Paid (`GRSAI_API_KEY`) | Photorealism, T2I + I2I via `images: [...]`; **this user's primary backend** | Yes — `images: [base64_or_url]` | Good (CN-native) |
| **FAL (default)** | Paid (Nous-managed gateway) | 18-model catalog (FLUX 2, Z-Image, Nano Banana, GPT Image, Recraft, Imagen 4, Qwen, Ideogram) | Per-model; FLUX-style I2I works | OK (not native) |
| **MiniMax CN `image-01`** | Paid (`MINIMAX_CN_API_KEY`) | Photorealism, I2I subject lock via `subject_reference` | **First-class — native `subject_reference` array** | Excellent (CN-native) |
| **MiniMax CN `image-01-live`** | Paid (same key) | Style-mixed (hand-drawn / cartoon / 风格化) — same subject lock as image-01, plus `style` parameter | **First-class — same `subject_reference` + extra `style`** | Excellent |
| OpenAI `gpt-image-1.5` | Paid (OpenAI key) | Photorealism | Yes (I2I) | OK |
| xAI Grok image | Paid (xAI key) | Photorealism | Per-model | OK |
| krea / openai-codex | Varies | Per-model catalog | Per-model | Varies |

**For this user (as of 2026-06-15):** **Grsai/gpt-image-2** is the primary backend for character-distillation image generation. MiniMax CN is retained as fallback. FAL is available but not preferred for this user's distillation work. See the Grsai section below for protocol details.

**Default first try (general):** FAL (already configured, no env changes). Switch to MiniMax CN when the user needs:
- CN-native Chinese quality
- Native `subject_reference` for character consistency across many images
- A model not in FAL's catalog

**Don't switch to MiniMax CN** when:
- Grsai/gpt-image-2 is already serving the user's needs (this user's primary)
- FAL is already serving the user's needs
- The user has no `MINIMAX_CN_API_KEY` set in `.env` (check before proposing)

---

## MiniMax CN — the key facts that matter for distillation

**Endpoint:** `POST https://api.minimaxi.com/v1/image_generation`

**Auth:** `Authorization: Bearer <MINIM...>`

**Models:**
- `image-01` — photorealism, T2I + I2I
- `image-01-live` — photorealism + style mixing, T2I + I2I; **only this model accepts the `style` parameter**

**The killer feature for character distillation — `subject_reference`:**

```json
{
  "model": "image-01",
  "prompt": "...",
  "subject_reference": [
    {
      "type": "character",
      "image_file": "https://...or local path..."
    }
  ]
}
```

This is the "lock the character looks the same across N images" lever. Without it, every T2I generation drifts. With it, `image-01` / `image-01-live` produce new images that preserve the subject's identity — exactly what character distillation needs for tier previews, scene renders, and tier-based outfit variations.

**Other useful params:**
- `aspect_ratio` — `1:1` (default), `16:9`, `4:3`, `3:2`, `2:3`, `3:4`, `9:16`, `21:9` (image-01 only)
- `width` / `height` — `image-01` only, [512, 2048], multiples of 8; `aspect_ratio` takes priority if both set
- `response_format` — `url` (24h expiry) or `base64`
- `seed` — reproducible
- `n` — 1 to 9 images per request
- `prompt_optimizer` — auto-rewrite prompt (default false; **leave false for distillation — you want your exact prompt**, not the model's optimization)
- `aigc_watermark` — default false

**Limits:**
- `prompt` max 1500 characters
- `n` max 9
- Image URLs valid 24h only — **download immediately** if you want to keep the image

---

## How to plug MiniMax CN into Hermes

Hermes's `image_gen` is plugin-based. As of 2026-06-12, **MiniMax is NOT a built-in image_gen provider** (only fal/krea/openai/openai-codex/xai). The integration paths:

1. **Write a new `plugins/image_gen/minimax/__init__.py` + `plugin.yaml`** — registers `MiniMaxImageGenProvider` against the registry. Reference the FAL plugin's structure (`plugins/image_gen/fal/__init__.py`) for the registration adapter pattern.
2. **Set `image_gen.provider: minimax`** in `config.yaml` (use `hermes config set image_gen.provider minimax`, never edit config.yaml directly).
3. **Restart gateway** — `image_gen.provider` is read at provider resolution time; mid-session changes don't take effect.

**The actual API call is one HTTP POST** — no queue/polling like FAL. Straightforward to implement.

---

## Grsai `gpt-image-2` — this user's primary backend (as of 2026-06-15)

> **Why this matters:** This user switched from MiniMax CN `image-01` to Grsai `gpt-image-2` as the primary image-gen backend for the example-project distillation project. MiniMax CN is retained as a fallback. Any future character-distillation work for this user should default to Grsai/gpt-image-2 unless explicitly told otherwise.

**Endpoint:** `POST https://grsaiapi.com/v1/api/generate`
**Fallback endpoint:** `https://grsai.dakka.com.cn`
**Auth:** `Authorization: Bearer <GRSAI...>`

**Models:**
- `gpt-image-2` — standard, photorealism, T2I + I2I
- `gpt-image-2-vip` — 2K/4K HD output

**I2I (subject lock) field — `images: [...]` array:**
```json
{
  "model": "gpt-image-2",
  "prompt": "...",
  "images": ["<base64_or_url>"],
  "aspectRatio": "1024x1536",
  "replyType": "json"
}
```

**Critical protocol differences from MiniMax CN:**
| Dimension | MiniMax CN | Grsai/gpt-image-2 |
|---|---|---|
| I2I field | `subject_reference` | `images: [...]` array |
| Aspect ratio field | `aspect_ratio` (snake_case) | `aspectRatio` (camelCase) |
| Size values | `1:1`, `16:9`, etc. | `1024x1024`, `1024x1536`, etc. |
| Reply type | `response_format: "url"` | `replyType: "json"` |

**Allowed aspect ratios:** `1024x1024`, `1024x1536`, `1536x1024`, `2000x1000`, `1000x2000`, `2000x667`, `667x2000`

**Additional params:**
- `thinking` — `off` / `low` / `medium` / `high`
- `background` — `auto` / `transparent` / `opaque`
- `seed` — int, for reproducibility
- `n` — 1 to 10 images per request

**API key resolution order (Windows):**
1. `config.json` `apiKey` field (if not placeholder `GRSAI_API_KEY_PENDING`)
2. `GRSAI_API_KEY` environment variable
3. Auto-fallback from `%LOCALAPPDATA%/hermes/.env` (NOT `{HERMES_HOME}/.env` — on Windows, Hermes .env lives under LOCALAPPDATA)

**SSL/network resilience:** Grsai's endpoint occasionally drops SSL handshakes. The client script retries once after 5s on `SSLError` / timeout / connection reset. This is a proven workaround — do not treat first-attempt failures as permanent.

**撞墙 (content block) handling — hard rule (user's `养眼 v2.15.0` policy):**
HTTP 400 from Grsai = content filter hit. **Do not retry, do not downgrade to another model, do not try curl directly.** Report the prompt + error to the user and let them decide (replace words / change direction / skip).

**Client script:** `projects/example-project-identity-distillation/skills/distill-image/scripts/distill-image.py` — 0-dependency Python client with:
- `gen` (T2I) and `edit` (I2I) subcommands
- Auto base64 conversion for local image paths
- SSL retry (1 attempt after 5s)
- Exit codes: 0=ok, 1=API error, 2=blocked(撞墙), 3=timeout, 4=file error, 5=config error

**Usage:**
```bash
# T2I
python distill-image.py gen "<prompt>" --aspect=1024x1536 --n=1

# I2I (anchor lock)
python distill-image.py edit "<anchor.jpg|URL>" "<prompt>" --aspect=1024x1536
```

**Gold 2 questions (ask before every batch):**
1. **Protocol fields correct?** Grsai uses `images: [...]` + `aspectRatio` (camelCase) — NOT `subject_reference` or `aspect_ratio`
2. **Anchor composition = output composition?** Half-body anchor → half-body output only. Full-body anchor needed for full-body output.

---

## How to plug `subject_reference` into the distillation pipeline

**Once Phase 3 (anchors) is complete, the user has 1 selected anchor image.** That image is the "subject reference" for all subsequent Phase 4 generations (tier previews, scene renders).

**Pipeline:**

1. Phase 3 produces `assets/anchors/v1.0/front_45.png` (or similar — user's selection)
2. Phase 4 generation calls include that file as `subject_reference`
3. Each tier preview / scene render uses:
   - `subject_reference: [{ type: "character", image_file: "<path to front_45.png>" }]`
   - `prompt`: tier config + scene config (e.g., "wearing black blazer and white shirt, formal meeting, …")
4. Result: same face, different context — exactly what the tier system needs

**Failure mode — drift even with `subject_reference`:** if the prompt is *too* descriptive of the face (e.g., "oval face with V-jaw and M-lips"), `image-01` will blend your text description with the subject reference, producing a hybrid. **Best practice:** keep the face out of the prompt for Phase 4 generations, let the `subject_reference` carry the face. The prompt only describes outfit / pose / context / lighting.

---

## For FAL users — equivalent of `subject_reference`

FAL's `image_generate` tool doesn't expose a generic `subject_reference` field, but **specific FAL models support I2I via different mechanisms**:

- FLUX.1-dev / FLUX.1-schnell — use `image` arg (the reference image) + prompt for I2I
- Other models — consult FAL model catalog

**For FAL-based Phase 3 + Phase 4:** the "lock subject" pattern is: generate the front_45 anchor (T2I) → use it as the `image` arg for all subsequent I2I generations. Same effect as `subject_reference`, different API surface.

---

## 5-prompt variant pattern (P16 reference)

When generating the initial anchor candidates or tier previews, write **at least 5 distinct prompt variants** instead of one. The user picks from the resulting 10-15 images. See `references/phase-3-prompt-templates.md` for the variant pattern (cool urban / sweet girlish / cold glamorous / gentle intellectual / extreme cool-white). Each variant targets a different style axis, gives the user real choices, and ensures at least one of them hits.

The five variants in the example-project project's `prompts/README.md` are a working example of this pattern — copy and adapt for new characters.

---

## Quick sanity checks before generating

- [ ] User selected the model backend? Or defaulting to FAL?
- [ ] `MINIMAX_CN_API_KEY` set in `.env` (if using MiniMax CN)?
- [ ] Aspect ratio matches the asset directory's intended framing (anchor set: square; tier preview: portrait or square; scene render: depends on scene)?
- [ ] For Phase 4 I2I: a Phase 3 anchor exists, is selected by user, and its path is in the prompt config?
- [ ] Prompt length under 1500 chars (MiniMax limit)?
- [ ] For 1-9 `n` per request, are we staying under any per-minute rate limit?
- [ ] Will we save the image before URL expiry (24h for MiniMax) or as base64?

---

## See also

- `phase-3-prompt-templates.md` — per-view anchor prompt templates
- `phase-4-tier-scene-patterns.md` — tier + scene config patterns
- `prompts/README.md` (in your project) — the fan-out + RESULTS.md table structure
