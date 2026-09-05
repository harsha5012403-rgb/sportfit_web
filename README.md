# Sportfit Website

Marketing site for Sportfit — floodlit turf, courts, and coaching across six
Bengaluru branches (ECC, ITPL, Whitefield, JP Nagar, Kundalahalli, Ramamurthy
Nagar).

## Structure

- **`site/`** — the actual deployable website. Every page is a single,
  self-contained HTML file (CSS and images are inlined), so this folder can
  be deployed as-is to any static host (Netlify, Vercel, GitHub Pages, etc.)
  with zero build step.
- **`src/`** — the source used to *generate* `site/`. `generate.py` is a
  Python script that builds every page from shared templates (nav, footer,
  branch data, coaching sections, etc.) plus `styles.css`, `script.js`, and
  the `*-b64.txt` image assets it embeds.

## Making changes

Edit `src/generate.py` (page content/structure) or `src/styles.css`
(design), then regenerate:

```bash
cd src
python3 generate.py
```

This rebuilds every `.html` file in place inside `src/`. Copy the updated
files into `site/` to publish them:

```bash
cp src/*.html site/
```

## Deployment

`site/` is a static site — no build step, no dependencies. Point Netlify
(or any static host) at this folder and it just works. Custom domain:
**sportfitblr.in**.

## Pages

| Page | File |
|---|---|
| Home | `index.html` |
| Sportfit ECC | `ecc.html` |
| Sportfit ITPL | `itpl.html` |
| Sportfit Whitefield | `whitefield.html` |
| Sportfit JP Nagar | `jpnagar.html` |
| Sportfit Kundalahalli | `kundalahalli.html` |
| Sportfit Ramamurthy Nagar | `ramamurthynagar.html` |
| Privacy Policy | `privacy-policy.html` |
| Terms & Conditions | `terms-and-conditions.html` |
| Account Deletion | `account-deletion.html` |
| App Support | `app-support.html` |
