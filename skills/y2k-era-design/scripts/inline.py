#!/usr/bin/env python3
"""Puts a page into one HTML file: stylesheets, scripts, pictures, fonts and url(...) go inside.

  python inline.py page.html -o done.html
Addresses with http(s), data: and #anchors stay as they are.
"""
import argparse, base64, mimetypes, os, re
mimetypes.add_type('font/woff2', '.woff2'); mimetypes.add_type('image/svg+xml', '.svg')
missing = []
def data_uri(base, u):
    f = os.path.normpath(os.path.join(base, u.split('?')[0].split('#')[0]))
    if not os.path.isfile(f): missing.append(u); return u
    return 'data:%s;base64,%s' % (mimetypes.guess_type(f)[0] or 'application/octet-stream', base64.b64encode(open(f, 'rb').read()).decode())
is_local = lambda u: u and not re.match(r'(?:[a-z]+:|//|#|%23)', u, re.I)
def css(t, base): return re.sub(r'url\(\s*(["\']?)([^"\')]+)\1\s*\)', lambda m: f'url({data_uri(base, m.group(2))})' if is_local(m.group(2)) else m.group(), t)
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('file'); p.add_argument('-o', '--out', required=True); a = p.parse_args()
    b = os.path.dirname(os.path.abspath(a.file)); t = open(a.file, encoding='utf-8').read()
    def link(m):
        u = re.search(r'href="([^"]+)"', m.group()).group(1); f = os.path.join(b, u)
        if not is_local(u) or not os.path.isfile(f): return m.group()
        return '<style>\n' + css(open(f, encoding='utf-8').read(), os.path.dirname(f)) + '\n</style>'
    def js(m):
        f = os.path.join(b, m.group(1)); return '<script>\n' + open(f, encoding='utf-8').read().replace('</script', '<\\/script') + '\n</script>' if is_local(m.group(1)) and os.path.isfile(f) else m.group()
    t = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + css(m.group(2), b) + m.group(3), t, flags=re.S)
    t = re.sub(r'style="([^"]*url\([^"]*)"', lambda m: 'style="' + css(m.group(1), b) + '"', t)
    t = re.sub(r'<link[^>]+rel="stylesheet"[^>]*>', link, t); t = re.sub(r'<script[^>]*\ssrc="([^"]+)"[^>]*>\s*</script>', js, t)
    t = re.sub(r'(<(?:img|source|audio|video|image|input)\b[^>]*?\s(?:src|href|poster|srcset)=")([^"]+)(")', lambda m: m.group(1) + (data_uri(b, m.group(2)) if is_local(m.group(2)) else m.group(2)) + m.group(3), t)
    open(a.out, 'w', encoding='utf-8').write(t); print(a.out, os.path.getsize(a.out) // 1024, 'KB', '| not found: ' + ', '.join(sorted(set(missing))) if missing else '')
if __name__ == '__main__': main()
