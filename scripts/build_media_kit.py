"""Build the offline book-club media kit from an explicit list of public files."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import argparse

DOCS = Path(__file__).resolve().parents[1] / "document"
CHAPTERS = {
    "voice": ("一起听写", "一句话里改了日期", "text ready restore"),
    "clarify": ("一起说清", "邀请谁来参加读书会", "reader note ready"),
    "write": ("一起写作", "最后一句，留给自己写", "edit select save"),
    "draw": ("一起画画", "给河湾添三只鸟", "river size save"),
    "read": ("一起阅读", "一座桥，怎么读成了两座", "select quote discuss"),
    "memory": ("一起记忆", "下次还记得怎么开场吗", "search note history"),
}


def files():
    yield "try-together.png", (DOCS / "media/try-together.png").read_bytes()
    yield "share.md", (DOCS / "share.md").read_bytes().replace(b"\r\n", b"\n")
    media = ["cover.png", "together.mp4", "riverside.pdf", "riverside.svg", "riverside.txt"]
    chapters = []
    for key, (name, title, steps) in CHAPTERS.items():
        pictures = [f"{key}-{step}.png" for step in steps.split()]
        video = f"{key}.mp4"
        media.extend([video, *pictures])
        links = " · ".join(
            f'<a href="showcase/{p}">原图 {i}</a>' for i, p in enumerate(pictures, 1)
        )
        chapters.append(f"""<article>
<h2>{name}</h2><p>{title}</p>
<video aria-label="{name}" controls playsinline preload="none"
 poster="showcase/{pictures[0]}" src="showcase/{video}"></video>
<p><a href="showcase/{video}">短片 21 秒</a> · {links}</p></article>""")
    for file in media:
        yield f"showcase/{file}", (DOCS / "showcase" / file).read_bytes()
    page = (DOCS / "media/gallery.html").read_text("utf-8")
    yield "index.html", page.replace("<!-- chapters -->", "\n".join(chapters)).encode()


def build(destination):
    with ZipFile(destination, "x") as archive:
        for name, data in files():
            archive.writestr(ZipInfo(name), data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New ZIP file to create")
    build(parser.parse_args().destination)
