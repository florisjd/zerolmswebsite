# zerolms.com.au

Static marketing site for ZeroLMS, in the same design system as the Send and Sign site.

- Pages are written in `src/pages/*.html`; shared header and footer are in `src/`.
- Run `python build.py` to regenerate the `.html` files, `sitemap.xml` and cache-busting links at the repository root. Commit the built files: Hostinger serves the repository root as-is.
- Hero images: `docs/Gemini-hero-prompts.md` and `python scripts/resize_hero.py <image> <name>`.
- `contact-submit.php` emails demo and trial requests to floris@zerolms.com.au.
- `.htaccess` blocks `src/`, `scripts/`, `docs/` and `.py`/`.md` files from being served.
