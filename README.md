# misbaha-landing

Website for **Misbaha Tasbih Counter** by tappStudio, served at https://misbaha.tappstudio.in from GitHub Pages (branch `release`, repo root). Plain HTML, CSS and JS: no build step for the page itself.

| URL | File |
| --- | --- |
| `/` | `index.html` (inline CSS and JS) |
| `/privacy-policy/` | `privacy-policy/index.html`, built from `legal-src/privacy-policy.md` |
| `/terms/` | `terms/index.html`, built from `legal-src/terms.md` |
| `/support/` | `support/index.html`, built from `legal-src/support.md` |

The old URLs on tappstudio.in (`/mytasbih/privacy-policy`, `/mytasbih/terms`, `/mytasbih/support`, `/mytasbih/terms-of-service.html`) are redirect stubs in the `tappstudio-landing` repo that point here. Store listings and older app builds still use them, so keep them.

## Preview

```bash
python3 -m http.server 8125
```

## Editing

- **Legal pages:** edit `legal-src/*.md`, then run `python3 tools/build_legal.py`. It uses the `markdown` package if installed, otherwise a small built-in converter. Styling is `assets/legal.css`.
- **Screenshots, scenes, watch shots, bead art, icons, hero video:** `bash assets/build-assets.sh` pulls them again from `~/Projects/My Tasbih Counter` (needs `sips`, `cwebp`, `ffmpeg`). Sources: `store/screenshots_v2/png/`, `store/screenshots_v2/src/scenes/`, `assets/beads/`, `assets/tassels/`, `store/creative_assets/png/header_21x9_3840x1646.mp4`.
- **OG image:** edit `assets/og-src/og.html`, then render it with headless Chrome:
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --allow-file-access-from-files --window-size=1200,630 --virtual-time-budget=4000 --screenshot="$PWD/assets/og.png" "file://$PWD/assets/og-src/og.html"`

## Brand and copy rules

- Tokens come from the app (`store/screenshots_v2/src/tokens.css`): gold `#D4AF37`, champagne `#EBD9A4`, ivory `#F7F3EA`, night `#36363A` to `#121213`, and the gemstone tones (aqeeq, jade, amber, feroza, oud, rose). Red Hat Display with italic accent words, Red Hat Text for body, Inter 200 for counts, Amiri for Arabic.
- Premium black and gold. Never name the audience. No crescent motifs, no bead or tassel counts, simple tasbihs only.
- No em or en dashes. No "private" or "no tracking" claims: the app uses PostHog analytics with session replay.
- Prime is a one-time purchase. Don't print a price, it differs by country.

## Deploy

1. Push to `release` on `github.com/ibrahimbroachwala/misbaha-landing`.
2. Settings, Pages: Deploy from a branch, `release`, `/ (root)`. Custom domain `misbaha.tappstudio.in` (matches `CNAME`), then Enforce HTTPS once the certificate is issued.
3. DNS (Hostinger, zone `tappstudio.in`): CNAME `misbaha` to `ibrahimbroachwala.github.io`.

`.nojekyll` must stay so GitHub Pages serves the folders as they are.
