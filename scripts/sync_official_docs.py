#!/usr/bin/env python3
"""
Syncs the official Luduvo documentation from https://docs.luduvo.com/sitemap.xml
into clean Markdown files under docs/official/.
"""

import concurrent.futures
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

SITEMAP_URL = "https://docs.luduvo.com/sitemap.xml"
ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "docs" / "official"
USER_AGENT = "LuduvoDocsSync/1.0"


class ArticleToMarkdown(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.in_code_block = False
        self.code_lang = ""
        self.code_buf = []
        self.in_inline_code = False
        self.skip_depth = 0
        self.list_stack = []  # ("ul"|"ol", counter)
        self.in_table = False
        self.table_rows = []
        self.current_row = []
        self.cell_buf = []
        self.in_cell = False
        self.link_stack = []
        self.in_heading = False
        self.in_admonition_title = False

    def _emit(self, text: str):
        if self.skip_depth > 0:
            return
        if self.in_code_block:
            self.code_buf.append(text)
        elif self.in_cell:
            self.cell_buf.append(text)
        else:
            self.out.append(text)

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        cls = attrs_dict.get("class", "")

        # Skip headerlink pilcrows, skip links, copy buttons, nav/script/style
        if self.skip_depth > 0:
            self.skip_depth += 1
            return
        if tag in ("script", "style", "svg", "button", "nav"):
            self.skip_depth = 1
            return
        if tag == "a" and ("headerlink" in cls or attrs_dict.get("id") == "__skip"):
            self.skip_depth = 1
            return
        if tag == "span" and "linenos" in cls:
            self.skip_depth = 1
            return

        # Code block container
        if tag == "div" and "highlight" in cls:
            m = re.search(r"language-([a-zA-Z0-9_+-]+)", cls)
            self.code_lang = m.group(1) if m else ""
            return

        if tag == "pre":
            self.in_code_block = True
            self.code_buf = []
            return

        if tag == "code":
            if not self.in_code_block:
                self.in_inline_code = True
                self._emit("`")
            return

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            self.in_heading = True
            self._emit(f"\n\n{'#' * level} ")
            return

        if tag == "p":
            if "admonition-title" in cls:
                self.in_admonition_title = True
                self._emit("\n\n> **")
            elif not self.in_cell:
                self._emit("\n\n")
            return

        if tag == "br":
            self._emit("\n" if not self.in_cell else " ")
            return

        if tag == "hr":
            self._emit("\n\n---\n\n")
            return

        if tag in ("strong", "b"):
            self._emit("**")
            return

        if tag in ("em", "i"):
            self._emit("*")
            return

        if tag == "ul":
            self.list_stack.append(["ul", 0])
            self._emit("\n")
            return

        if tag == "ol":
            self.list_stack.append(["ol", 0])
            self._emit("\n")
            return

        if tag == "li":
            indent = "  " * max(0, len(self.list_stack) - 1)
            if self.list_stack and self.list_stack[-1][0] == "ol":
                self.list_stack[-1][1] += 1
                bullet = f"{self.list_stack[-1][1]}. "
            else:
                bullet = "- "
            self._emit(f"\n{indent}{bullet}")
            return

        if tag == "blockquote":
            self._emit("\n\n> ")
            return

        if tag == "a":
            if self.in_code_block:
                return
            href = attrs_dict.get("href", "")
            self.link_stack.append(href)
            self._emit("[")
            return

        if tag == "table":
            self.in_table = True
            self.table_rows = []
            return

        if tag == "tr":
            self.current_row = []
            return

        if tag in ("th", "td"):
            self.in_cell = True
            self.cell_buf = []
            return

    def handle_endtag(self, tag):
        if self.skip_depth > 0:
            self.skip_depth -= 1
            return

        if tag == "pre":
            code = "".join(self.code_buf).strip("\n")
            self.in_code_block = False
            self.code_buf = []
            lang = self.code_lang
            self.code_lang = ""
            self._emit(f"\n\n```{lang}\n{code}\n```\n\n")
            return

        if tag == "code":
            if not self.in_code_block and self.in_inline_code:
                self.in_inline_code = False
                self._emit("`")
            return

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.in_heading = False
            self._emit("\n")
            return

        if tag in ("strong", "b"):
            self._emit("**")
            return

        if tag in ("em", "i"):
            self._emit("*")
            return

        if tag in ("ul", "ol"):
            if self.list_stack:
                self.list_stack.pop()
            self._emit("\n")
            return

        if tag == "p":
            if self.in_admonition_title:
                self.in_admonition_title = False
                self._emit("**\n")
            return

        if tag == "a":
            if self.in_code_block:
                return
            href = self.link_stack.pop() if self.link_stack else ""
            if href:
                self._emit(f"]({href})")
            else:
                self._emit("]")
            return

        if tag in ("th", "td"):
            self.in_cell = False
            cell_text = " ".join("".join(self.cell_buf).split()).replace("|", "\\|")
            self.current_row.append(cell_text)
            self.cell_buf = []
            return

        if tag == "tr":
            if self.current_row:
                self.table_rows.append(self.current_row)
            self.current_row = []
            return

        if tag == "table":
            self.in_table = False
            if self.table_rows:
                max_cols = max(len(r) for r in self.table_rows)
                lines = []
                for idx, row in enumerate(self.table_rows):
                    padded = row + [""] * (max_cols - len(row))
                    lines.append("| " + " | ".join(padded) + " |")
                    if idx == 0:
                        lines.append("| " + " | ".join(["---"] * max_cols) + " |")
                self._emit("\n\n" + "\n".join(lines) + "\n\n")
            self.table_rows = []
            return

    def handle_data(self, data):
        if self.skip_depth > 0:
            return
        if self.in_code_block:
            self._emit(data)
        else:
            # Collapse pure indentation whitespace between block elements
            if not data.strip() and "\n" in data:
                if self.in_cell:
                    self._emit(" ")
                return
            self._emit(data)


def html_to_markdown(html_str: str, url: str) -> str:
    m = re.search(r"<article[^>]*>(.*?)</article>", html_str, re.S)
    body = m.group(1) if m else html_str
    parser = ArticleToMarkdown()
    parser.feed(body)
    text = "".join(parser.out)
    # Clean up excessive blank lines and trailing spaces
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return f"<!-- Source: {url} -->\n\n{text}\n"


def fetch_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")


def url_to_relpath(url: str) -> Path:
    path = urlparse(url).path.strip("/")
    if not path:
        return Path("index.md")
    if path.endswith(".html"):
        return Path(path[:-5] + ".md")
    return Path(path + ".md")


def process_url(url: str):
    html_str = fetch_url(url)
    md = html_to_markdown(html_str, url)
    rel = url_to_relpath(url)
    dest = OUT_DIR / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(md, encoding="utf-8")
    return str(rel)


def main():
    print(f"Fetching sitemap from {SITEMAP_URL}...")
    sitemap = fetch_url(SITEMAP_URL)
    urls = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    print(f"Found {len(urls)} pages.")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    ok = 0
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        fut_to_url = {ex.submit(process_url, u): u for u in urls}
        for fut in concurrent.futures.as_completed(fut_to_url):
            u = fut_to_url[fut]
            try:
                fut.result()
                ok += 1
            except Exception as e:
                errors.append((u, str(e)))

    print(f"Synced {ok}/{len(urls)} pages to {OUT_DIR}")
    if errors:
        print(f"Errors ({len(errors)}):", file=sys.stderr)
        for u, err in errors[:10]:
            print(f"  {u}: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
