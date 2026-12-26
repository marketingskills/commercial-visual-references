"""Render a trusted reference manifest to a standalone HTML file."""
import argparse
import base64
from html import escape
import json
from pathlib import Path
from urllib.parse import urlsplit


STYLE = """
*{box-sizing:border-box}
:root{color-scheme:dark;--paper:#f6f1e4;--accent:#f4b57f;--rule:#43504c}
body{margin:auto;max-width:1220px;padding:2vw 4vw;background:#111917;color:var(--paper);
  font:17px/1.5 system-ui,sans-serif;overflow-wrap:anywhere}
header,section,footer{border-top:1px solid var(--rule);padding:20px 0}
header>div{display:flex;align-items:center;justify-content:space-between;gap:12px}
header button{flex:none;font-size:14px;margin:0}
header small{margin:0}
h1,h2,.lead{font:normal clamp(34px,4vw,54px)/1.09 Georgia,serif;letter-spacing:-.025em;margin:.25em 0}
h1{font-size:clamp(52px,7vw,86px)}
.lead{font-size:clamp(22px,2.4vw,30px);line-height:1.26;max-width:55ch}
p{margin:5px 0 16px;max-width:70ch}
small,b,a{color:var(--accent)}
small,b{display:block;font:600 13px/1.4 system-ui;letter-spacing:.08em;text-transform:uppercase;margin-bottom:7px}
a{text-underline-offset:4px}
button{color:inherit;background:#20322d;border:1px solid #6b817a;border-radius:4px;
  padding:.55em .9em;font:inherit;cursor:pointer;margin:8px 0}
button:hover,button:focus-visible{background:#345147}
figure{margin:20px 0 18px;break-inside:avoid}
img{display:block;max-height:74vh;width:100%;object-fit:contain;background:#0a0e0d}
[hidden]{display:none!important}
.strip{overflow-x:auto}
.strip img{min-width:860px;max-height:none}
figcaption{font-size:14px;color:#c5ccc6;display:flex;flex-wrap:wrap;justify-content:space-between;
  align-items:center;gap:4px 18px;padding:10px 0}
.notes{display:grid;grid-template-columns:1fr 1fr;gap:3vw}
.direction{padding-top:18px;border-top:1px solid var(--rule)}
.quiet .notes,.quiet footer{display:none}
@media screen and (max-width:930px){
  .strip+figcaption:before{content:'Scroll frames  →';width:100%;font-size:12px;color:var(--accent)}}
@media(max-width:680px){.notes{display:block} body{font-size:16px} h2{font-size:34px}
  header>div{flex-wrap:wrap}header small{font-size:11px}}
@media print{body{background:white;color:#111;max-width:none;padding:0;font:11pt/1.35 sans-serif}
  a,small,b,figcaption{color:#222}button{display:none}section{break-before:page}
  .strip img{min-width:0}img{max-height:40vh}.pair img[hidden]{display:block!important}
  .pair{display:flex}.pair img{width:50%}figure{margin:10px 0}h2{font-size:25pt}}
"""
SCRIPT = """
const toggle = document.querySelector('#notes');
toggle.onclick = () => {
  const quiet = document.body.classList.toggle('quiet');
  toggle.textContent = quiet ? 'Show direction notes' : 'Hide direction notes';
};
for (const flip of document.querySelectorAll('.flip')) {
  const [a,b] = flip.closest('figure').querySelectorAll('img');
  flip.onclick = () => {
    a.hidden = !a.hidden;
    b.hidden = !a.hidden;
    flip.textContent = a.hidden ? 'B · Switch to A' : 'A · Switch to B';
  };
}
"""


def field(obj, key):
    if not isinstance(obj, dict) or not isinstance(obj.get(key), str) or not obj[key].strip():
        raise ValueError(f"Missing or empty text field '{key}'")
    return escape(obj[key].strip())


def entries(obj, key):
    if not isinstance(obj, dict) or not isinstance(obj.get(key), list) or not obj[key]:
        raise ValueError(f"Expected a nonempty '{key}' list")
    return obj[key]


def embed(root, path):
    if not isinstance(path, str) or not path.strip():
        raise ValueError("Expected a local image path")
    data = (root / path).read_bytes()
    if data.startswith(b'\xff\xd8\xff'):
        kind = 'jpeg'
    elif data.startswith(b'\x89PNG\r\n\x1a\n'):
        kind = 'png'
    elif data.startswith((b'GIF87a', b'GIF89a')):
        kind = 'gif'
    elif data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        kind = 'webp'
    else:
        raise ValueError(f"Unsupported image data in {path}")
    return f'data:image/{kind};base64,' + base64.b64encode(data).decode('ascii')


def figure(ref, root):
    name = field(ref, 'source')
    locator = field(ref, 'locator')
    seen = field(ref, 'seen')
    take = field(ref, 'take')
    link, media, flip = name, '', ''
    if 'url' in ref:
        href = field(ref, 'url')
        parsed = urlsplit(ref['url'].strip())
        if parsed.scheme not in ('http', 'https') or not parsed.hostname:
            raise ValueError(f"Invalid source URL for {name}")
        link = f'<a href="{href}" target="_blank" rel="noreferrer">{name} ↗</a>'
    if 'image' in ref:
        first = embed(root, ref['image'])
        media = f'<img src="{first}" alt="{name} · {seen}">'
        if 'compare' in ref:
            second = embed(root, ref['compare'])
            media = (f'<div class="pair">{media}<img src="{second}" '
                     f'alt="{name} · B · {locator}" hidden></div>')
            flip = '<button class="flip">A · Switch to B</button>'
        if ref.get('strip'):
            media = f'<div class="strip" tabindex="0">{media}</div>'
    elif 'compare' in ref or 'url' not in ref:
        raise ValueError(f"Supply an image or a source link for {name}. Comparison needs an image.")
    return f"""<figure>{media}<figcaption><span>{link} &nbsp; / &nbsp; {locator}</span>{flip}</figcaption>
<div class="notes"><p><b>In the source</b>{seen}</p><p><b>What to carry over</b>{take}</p></div></figure>"""


def render(data, root):
    title = field(data, 'title')
    chunks = [f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><style>{STYLE}</style><body>
<header><div><small>{field(data, 'status')}</small><button id="notes">Hide direction notes</button></div>
<h1>{title}</h1><p class="lead">{field(data, 'take')}</p></header><main>"""]
    for i, beat in enumerate(entries(data, 'beats'), 1):
        try:
            chunks.append(f"<section><small>{i:02} &nbsp; / &nbsp; {field(beat,'beat')}</small>"
                          f"<h2>{field(beat,'question')}</h2>")
            chunks.extend(figure(ref, root) for ref in entries(beat, 'refs'))
            chunks.append(f"""<div class="notes direction"><p><b>Our shot</b>{field(beat, 'shot')}</p>
<p><b>Check</b>{field(beat, 'test')}</p></div></section>""")
        except (ValueError, OSError) as exc:
            raise ValueError(f"Beat {i} — {exc}") from exc
    chunks.append('</main>')
    if 'next' in data:
        chunks.append(f'<footer><small>Next decision</small><p class="lead">{field(data,"next")}</p></footer>')
    chunks.append(f'<script>{SCRIPT}</script></body></html>')
    return '\n'.join(chunks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding='utf-8'))
        page = render(data, args.manifest.parent)
        out = args.output.open('x', encoding='utf-8')
        try:
            with out:
                out.write(page)
        except OSError:
            args.output.unlink(missing_ok=True)
            raise
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
