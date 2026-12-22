"""Builds the ZeroLMS website into public/ from src/. Run: python3 build.py"""
import hashlib, html, json, os, re, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = os.path.join(ROOT, 'src'), ROOT
SITE = 'https://zerolms.com.au'
pages = json.load(open(os.path.join(SRC, 'pages.json'), encoding='utf8'))
header = open(os.path.join(SRC, 'header.html'), encoding='utf8').read()
footer = open(os.path.join(SRC, 'footer.html'), encoding='utf8').read()

def ver(path):
    return hashlib.sha256(open(os.path.join(OUT, path.lstrip('/')), 'rb').read()).hexdigest()[:8]

def hero(m):
    a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
    name, side = a['name'], a.get('side', 'right')
    srcset = lambda ext: ', '.join(f'/assets/hero/{name}-{w}.{ext} {w}w' for w in (960, 1440, 1920))
    return f'''<section class="photo-hero panel-{side} panel-edge is-banner hf-r0-m0">
    <picture><source type="image/webp" srcset="{srcset('webp')}" sizes="100vw"><img class="photo-hero-img" src="/assets/hero/{name}-1920.jpg" srcset="{srcset('jpg')}" sizes="100vw"
      alt="{a['alt']}" width="1920" height="907" fetchpriority="high"></picture>
    <div class="container">
      <div class="hero-panel">'''

def build():
    for key, p in pages.items():
        body = open(os.path.join(SRC, 'pages', key + '.html'), encoding='utf8').read()
        body = re.sub(r'<hero ([^>]*)>', hero, body).replace('</hero>', '      </div>\n    </div>\n  </section>')
        url = SITE + ('/' if key == 'index' else '/' + key)
        nav = header.replace(f'data-page="{key}" href', f'data-page="{key}" aria-current="page" href')
        image = f"{SITE}/assets/hero/{p.get('hero', 'home')}-1920.jpg"
        t, d = html.escape(p['title']), html.escape(p['description'])
        head = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="robots" content="{p.get('robots', 'index, follow')}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_AU">
  <meta property="og:site_name" content="ZeroLMS">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#fffaf0">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" sizes="180x180">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="stylesheet" href="/css/base.css?v={ver('css/base.css')}">
  <link rel="stylesheet" href="/css/zerolms.css?v={ver('css/zerolms.css')}">
{p.get('extra_head', '')}</head>
<body>
'''
        scripts = ''.join(f'<script src="/js/{s}?v={ver("js/" + s)}" defer></script>\n' for s in ['main.js'] + p.get('scripts', []))
        out = head + nav + '\n<main id="main">\n' + body + '\n</main>\n\n' + footer + '\n' + scripts + '</body>\n</html>\n'
        open(os.path.join(OUT, key + '.html'), 'w', encoding='utf8').write(out)
    today = datetime.date.today().isoformat()
    urls = ''.join(f'  <url><loc>{SITE}{"/" if k == "index" else "/" + k}</loc><lastmod>{today}</lastmod></url>\n'
                   for k, p in pages.items() if 'noindex' not in p.get('robots', ''))
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print('built', len(pages), 'pages')

if __name__ == '__main__':
    build()
