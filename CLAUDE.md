# Prolion site — instructions for Claude

## Pull requests
- The owner has standing approval for Claude to merge its own pull requests in this repository without asking.
- Merge only once the Vercel preview deployment has built successfully and there are no unresolved review comments.
- Use squash merge. Then report the merged PR link to the owner.
- This applies to this repository only, not to the product repositories (Prixum, CredoTax, etc.).

## Editing the site
- HTML pages are generated. Edit `tools/build.py`, then run `python3 tools/build.py` and commit both.
- Shared styles and scripts live in `assets/site.css` and `assets/site.js`; keep every page on them.
- Respect `prefers-reduced-motion` for any new animation.
- Product claims must be verifiable from the live product or its source code. Label illustrative mock-ups as such.
