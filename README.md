# The Corum Banquet — Cinematic Reel

Vertical 9:16 Instagram reel production project. The renderer creates a 1080×1920 montage from supplied venue photos/videos with a restrained cinematic grade and a branded end card.

## Media needed

Place original/approved Corum Banquet venue photos and video clips in `assets/` (`.jpg`, `.jpeg`, `.png`, `.webp`, `.mp4`, `.mov`, `.m4v`). The public gallery page currently exposes only a minimal gallery listing in its accessible page text, so this project does not fabricate venue footage or substitute unrelated stock imagery.

## Render

Requires Python 3 and FFmpeg:

```bash
python render.py
```

Output: `output/the-corum-banquet-reel.mp4`

The output is silent by design; add a licensed music track in the final edit or provide one in the project for a music-mixed export.

## Brand direction

- Format: 1080×1920, 30 fps
- Mood: premium, warm, elegant, cinematic
- Palette: deep blacks, champagne gold, warm highlights
- Typography: refined serif title with minimal supporting copy
