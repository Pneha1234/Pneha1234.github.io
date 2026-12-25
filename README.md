# nehapandey.fi

The website of Neha Pandey, independent technology consultant, live at **https://nehapandey.com.np** (cPanel hosting). It's a static site with no server. GitHub Pages still builds a copy at pneha1234.github.io, which sends visitors to nehapandey.com.np and tells search engines that nehapandey.com.np is the main address.

**Updating the live site:** run `python build.py`, zip the contents of `_site/` (plus `hosting/htaccess.txt`, renamed to `.htaccess`), upload to `nehapandey.com.np/` in cPanel File Manager and extract.

## How it fits together

| Folder or file | What it holds |
|---|---|
| `src/content/site.json` | Email, phone, LinkedIn, availability, form delivery address |
| `src/content/analytics.json` | Google Analytics 4 switch and measurement ID (off until an ID is added; see ANALYTICS.md) |
| `src/content/seo.json` | Page titles and search descriptions, English and Finnish |
| `src/pages/en/`, `src/pages/fi/` | The content of each page. A page with no Finnish file is published in English only. |
| `src/templates/base.html` | Header, menu, footer and search metadata shared by every page |
| `assets/` | Styles, contact form script, fonts (self-hosted) and images |
| `build.py` | Builds everything into `_site/` |
| `.pages.yml` | Settings for the admin (Pages CMS) |
| `.github/workflows/deploy.yml` | Builds and publishes the site on every push to `master` |
| `legacy/` | The previous version of the site, kept for reference and not published (except `cpython-notes.html`) |

## Publish it the first time

1. Copy these files into your `Pneha1234.github.io` repository, then commit and push to `master`.
2. On GitHub, go to **Settings → Pages**. Under **Build and deployment**, set **Source** to **GitHub Actions**. The workflow publishes the site in about a minute.
3. Once nehapandey.fi is registered, add these DNS records at your registrar:
   - `A` records for `nehapandey.fi` pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`
   - a `CNAME` record for `www` pointing to `pneha1234.github.io`
4. Back in **Settings → Pages**, enter `nehapandey.fi` as the custom domain. When the check passes, tick **Enforce HTTPS**.
5. Send one test enquiry from the contact page. FormSubmit emails you an activation link the first time; click it, and later enquiries arrive normally.

## Edit content (admin)

Open https://nehapandey.fi/admin (or https://app.pagescms.org), sign in with GitHub and choose this repository.

- **Contact details and availability:** email, phone, availability text.
- **Page titles and search descriptions:** what Google shows for each page.
- **Page content:** the text of each page, as HTML.

Saving commits the change, and the site rebuilds automatically.

## Build locally

```
pip install jinja2
python build.py              # production build in _site/
python build.py --preview    # same, with links that also work without a web server's index handling
python -m http.server -d _site 8000
```
