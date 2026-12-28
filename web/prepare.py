"""Add navigation and the original PDF to each pdf2htmlEX output directory."""

import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
# Directory, language tag, label, PDF source, download label
VERSIONS = [
    ("", "en", "EN", "cv.pdf", "Download PDF"),
    ("cn", "zh-CN", "中文", "cv_cn.pdf", "下载 PDF"),
    ("ru", "ru", "RU", "cv_ru.pdf", "Скачать PDF"),
]


def prepare(output):
    styles = Path(__file__).with_name("toolbar.css").read_text(encoding="utf-8")
    for folder, lang, label, source, download in VERSIONS:
        page = output / folder / "index.html"
        html = page.read_text(encoding="utf-8")
        if not all(marker in html for marker in ('<html ', '</head>', '<body>', 'id="page-container"')):
            raise ValueError(f"Unexpected pdf2htmlEX markup in {page}")

        base = "../" if folder else "./"
        links = []
        for directory, code, name, _, _ in VERSIONS:
            url = base + (directory + "/" if directory else "")
            current = ' aria-current="page"' if code == lang else ""
            links.append(f'<a href="{url}" lang="{code}" hreflang="{code}"{current}>{name}</a>')

        suffix = "-" + folder.upper() if folder else ""
        nav = f"""
<nav id="cv-toolbar">
  {' '.join(links)}
  <a class="cv-download" href="./cv.pdf" download="Chi-Zhao-CV{suffix}.pdf">
    <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none"
         stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/>
    </svg>
    {download}
  </a>
</nav>"""
        head = f"""
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<style>{styles}</style>
<script>
document.addEventListener("DOMContentLoaded", function () {{
  const viewer = window.pdf2htmlEX?.defaultViewer;
  if (viewer?.pages?.[0]?.width() > viewer?.container?.clientWidth) viewer.fit_width();
}});
</script>
"""
        html = html.replace("<html ", f'<html lang="{lang}" ', 1)
        html = html.replace("<title></title>", f"<title>Chi Zhao (Vector) · CV · {label}</title>", 1)
        html = html.replace("</head>", head + "</head>", 1)
        html = html.replace("<body>", "<body>" + nav, 1)
        page.write_text(html, encoding="utf-8")
        shutil.copyfile(ROOT / source, page.with_name("cv.pdf"))


if __name__ == "__main__":
    prepare(Path(sys.argv[1]))
