#!/usr/bin/env python3
"""Insert the Watch section (YouTube embed) into the APFEA site's index.html.

Usage: put this script in the same folder as index.html and run:
    python3 apfea-watch-insert.py
Then check the change (git diff) and push as usual.

What it does (3 insertions, exact-match anchors, aborts if anything is off):
  1. Adds .video-wrap CSS before </style>
  2. Adds a "Watch" link to the top nav, after "The Idea"
  3. Adds the Watch section between the hero and <!-- 60 SECOND IDEA -->

Video: https://www.youtube.com/watch?v=XF4SI8kjgrE (Cut A v3, 2:14)
A backup index.html.bak is written first. Safe to re-run: it refuses if the
Watch section is already present.
"""
import sys

CSS = """
/* watch */
.video-wrap{position:relative;width:100%;aspect-ratio:16/9;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;background:#000}
.video-wrap iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
"""

NAV_LINK = '      <a href="#watch">Watch</a>\n'

SECTION = """
<!-- WATCH -->
<section id="watch" class="alt">
  <div class="wrap">
    <div class="sec-head">
      <h2>Watch: From Spec to System Foundry Flow Agent</h2>
      <p class="lead">Two minutes, end to end: why re-tape-outs happen, how the foundry flow agent watches all nine stages, and what pre-emptive Vt design buys you — in the foundry's PDK, across the interposer and 3D packaging, and back through the control tower.</p>
    </div>
    <div class="video-wrap">
      <iframe src="https://www.youtube.com/embed/XF4SI8kjgrE" title="From Spec to System Foundry Flow Agent — APFEA" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    </div>
    <p class="meta-line">2:14 · English narration · Demo numbers in the video are synthetic prototype data — not real silicon results.</p>
    <p><a class="dl-btn" href="https://www.youtube.com/watch?v=XF4SI8kjgrE">Watch on YouTube ↗</a>
    <a class="ghost-btn" href="https://github.com/wyan66-art/APFEA-">Code &amp; reports on GitHub ↗</a></p>
  </div>
</section>
"""


def insert_once(text, anchor, addition, where, label):
    n = text.count(anchor)
    if n != 1:
        sys.exit(f"ABORT: {label}: anchor found {n} times (expected exactly 1). Nothing changed.")
    if where == "before":
        return text.replace(anchor, addition + anchor)
    return text.replace(anchor, anchor + addition)


def main():
    try:
        with open("index.html", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        sys.exit("ABORT: no index.html in this folder. Put this script next to index.html and run it there.")
    original = text

    if 'id="watch"' in text:
        sys.exit("Already done: a Watch section is already in index.html. Nothing changed.")

    text = insert_once(text, "</style>", CSS, "before", "CSS")
    text = insert_once(text, '      <a href="#idea">The Idea</a>\n', NAV_LINK, "after", "nav link")
    # Watch section goes AFTER the hero's closing </div>, BEFORE the comment.
    anchor = "</div>\n\n<!-- 60 SECOND IDEA -->"
    if text.count(anchor) != 1:
        sys.exit("ABORT: Watch section: anchor found %d times (expected exactly 1). Nothing changed." % text.count(anchor))
    text = text.replace(anchor, "</div>\n" + SECTION + "\n<!-- 60 SECOND IDEA -->")

    with open("index.html.bak", "w", encoding="utf-8") as f:
        f.write(original)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(text)
    print("Done. 3 insertions made; backup saved as index.html.bak.")
    print("Check with: git diff --stat  (then git add / commit / push as usual)")


if __name__ == "__main__":
    main()
