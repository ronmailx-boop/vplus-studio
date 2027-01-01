"""Makes privacy.html from the three privacy-*.md files: python3 kosmofile/build.py"""
import html, pathlib, re

here = pathlib.Path(__file__).parent
LANGS = (("en", "ltr", "English"), ("he", "rtl", "עברית"), ("ru", "ltr", "Русский"))


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)


def body(markdown):
    out = []
    for block in re.split(r"\n\s*\n", markdown.strip()):
        if block.startswith("# "):
            out.append(f"<h1>{inline(block[2:])}</h1>")
        elif block.startswith("## "):
            out.append(f"<h2>{inline(block[3:])}</h2>")
        elif block.startswith("- "):
            out.append("<ul>\n" + "\n".join(f"<li>{inline(line[2:])}</li>" for line in block.splitlines()) + "\n</ul>")
        else:
            out.append(f"<p>{inline(block)}</p>")
    return "\n".join(out)


links = "\n".join(f'      <a href="#{code}" lang="{code}">{name}</a>' for code, _, name in LANGS)
parts = "\n".join(
    f'    <article id="{code}" lang="{code}" dir="{direction}">\n{body((here / f"privacy-{code}.md").read_text("utf-8"))}\n    </article>'
    for code, direction, _ in LANGS
)
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Kosmofile Privacy Policy | Vplus Studio</title>
<meta name="description" content="Kosmofile does not collect information about you and does not send your files anywhere.">
<meta name="theme-color" content="#1E1B3A">
<link rel="canonical" href="https://vplusstudio.app/kosmofile/privacy">
<link rel="icon" type="image/png" href="/assets/apps/kosmofile.png">
<link rel="stylesheet" href="/assets/legal.css">
<style>
.app {{ display: flex; align-items: center; gap: 12px; font-weight: 700; font-size: 1.1rem; }}
.app img {{ border-radius: 10px; }}
.legal-header {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 24px; padding-block: 10px; }}
.langs {{ display: flex; gap: 4px; }}
.langs a {{ display: flex; align-items: center; min-height: 48px; padding: 0 14px; border-radius: 24px; color: var(--text-primary); text-decoration: none; font-weight: 600; }}
.langs a:hover {{ background: var(--bg-elevated); }}
.langs a[aria-current] {{ background: var(--accent-purple); color: #fff; }}
a:focus-visible {{ outline: 3px solid var(--accent-teal-light); outline-offset: 2px; }}
article + article {{ margin-top: 72px; }}
.chosen article {{ display: none; margin: 0; }}
.chosen article.shown {{ display: block; }}
article {{ overflow-wrap: break-word; }}
</style>
</head>
<body>
  <header class="legal-header" dir="ltr">
    <div class="app"><img src="/assets/apps/kosmofile.png" alt="" width="44" height="44">Kosmofile</div>
    <nav class="langs" aria-label="Language">
{links}
    </nav>
  </header>
  <main class="legal-doc">
{parts}
  </main>
  <footer class="legal-footer">© 2027 <a class="back-link" href="/" style="color: inherit">Vplus Studio</a></footer>
<script>
// Shows one language: from the address (#he), else the language of the phone. Without JavaScript all three are on the page.
const codes = {[code for code, _, _ in LANGS]!r};
const phone = () => (navigator.languages || [navigator.language]).map(l => l.slice(0, 2).replace("iw", "he")).find(l => codes.includes(l)) || "en";
function show() {{
  const asked = location.hash.slice(1);
  const code = codes.includes(asked) ? asked : phone();
  document.querySelectorAll("article").forEach(a => a.classList.toggle("shown", a.id === code));
  document.querySelectorAll(".langs a").forEach(a => a.hash === "#" + code ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"));
  document.documentElement.lang = code;
  document.title = document.querySelector("#" + code + " h1").textContent + " | Vplus Studio";
  document.body.classList.add("chosen");
  scrollTo(0, 0);
}}
addEventListener("hashchange", show);
show();
</script>
</body>
</html>
"""
(here / "privacy.html").write_text(page, "utf-8")
