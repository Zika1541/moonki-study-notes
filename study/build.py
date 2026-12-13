#!/usr/bin/env python3
"""논문 스터디 시각 자료 생성기.

study/papers.json 에 논문 한 편을 추가한 뒤 저장소 루트에서
    python3 study/build.py
를 실행하면 아래가 만들어진다(덮어씀).
  - study/<id>.html      : GitHub Pages 용 논문별 한 장 페이지(목록에서 들어감)
  - study/index.html     : 모든 논문 목록 페이지
노트(.md)에는 아무것도 넣지 않는다. 노트 맨 위 요약 그림(SVG)은 본문과 중복이라
사용자 요청(2026-12-13)으로 폐지했다. 시각 자료·깨달음 규칙은 스터디 공통 지침 H절.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO_URL = "https://github.com/Zika1541/moonki-study-notes/blob/main/"
PAGES_URL = "https://zika1541.github.io/moonki-study-notes/"

LABELS = ["질문", "한 일", "알게 된 것", "말할 수 없는 것"]
TRACK = {"anthropic": "Anthropic 연구", "lab": "연구실 논문"}
FONT = "'Pretendard','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR','Noto Sans CJK KR',sans-serif"

# 디자인 원칙: 색 없이 검정·회색만, 위계는 글자 크기와 굵기로만. 박스·아이콘·이모지 없음.


def esc(s):
    return html.escape(s, quote=True)


CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#141414);--ink:light-dark(#111111,#e8e8e8);--mute:light-dark(#6b6b6b,#9a9a9a);--rule:light-dark(#e2e2e2,#333333)}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:17px/1.8 "Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere}
main{max-width:680px;margin:0 auto;padding:56px 22px 80px}
a{color:inherit;text-underline-offset:3px;text-decoration-thickness:1px}
.meta{color:var(--mute);font-size:14px;margin:0}
h1{font-size:30px;line-height:1.35;font-weight:700;margin:8px 0 0}
.kind{color:var(--mute);font-size:15px;margin:6px 0 0}
.line{font-size:19px;margin:28px 0 0}
hr{border:0;border-top:1px solid var(--rule);margin:36px 0}
dl{margin:0}
dt{font-size:14px;font-weight:700;color:var(--mute);margin-top:24px}
dt:first-child{margin-top:0}
dd{margin:2px 0 0}
.flow{font-weight:700}
.links{font-size:15px;color:var(--mute)}
.links a{margin-right:16px}
.back{font-size:14px;color:var(--mute);text-decoration:none}
ol.list{list-style:none;padding:0;margin:0}
ol.list li{padding:22px 0;border-top:1px solid var(--rule)}
ol.list li:last-child{border-bottom:1px solid var(--rule)}
ol.list a{font-size:19px;font-weight:700;text-decoration:none}
ol.list a:hover{text-decoration:underline}
ol.list p{margin:4px 0 0}
h2{font-size:20px;font-weight:700;margin:48px 0 12px}
h2 small{font-size:14px;font-weight:400;color:var(--mute);margin-left:6px}
"""

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
"""


def make_page(p):
    items = "\n".join(f"<dt>{i + 1}. {esc(LABELS[i])}</dt><dd>{esc(t)}</dd>" for i, t in enumerate(p["cards"]))
    links = [f'<a href="{REPO_URL}{esc(p["note"])}">정리 노트</a>']
    if p.get("extra"):
        links.append(f'<a href="{esc(p["extra"]["href"])}">{esc(p["extra"]["label"])}</a>')
    links.append(f'<a href="{esc(p["source"])}">원문</a>')
    if p.get("learning"):
        links.append(f'<a href="{REPO_URL}{esc(p["learning"])}">학습 과정 분석</a>')
    kind = f'<p class="kind">{esc(p["kind"])}</p>' if p.get("kind") else ""
    return (
        HEAD.format(title=esc(p["title"]), desc=esc(p["line"]), css=CSS)
        + f"""<body>
<main>
<a class="back" href="./">← 목록</a>
<p class="meta" style="margin-top:28px">{esc(TRACK[p['track']])} · {esc(p['date'])} · {esc(p['where'])}</p>
<h1>{esc(p['title'])}</h1>
{kind}
<p class="line">{esc(p['line'])}</p>
<hr>
<dl>
{items}
</dl>
<hr>
<p class="flow">{esc(p['flow'])}</p>
<hr>
<p class="links">{''.join(links)}</p>
</main>
</body>
</html>
"""
    )


def make_index(papers):
    def items(track):
        ps = sorted([p for p in papers if p["track"] == track], key=lambda p: p["date"], reverse=True)
        out = [
            f'<li><p class="meta">{esc(p["date"])} · {esc(p["where"])}</p>'
            f'<a href="{esc(p["id"])}.html">{esc(p["title"])}</a>'
            f'<p>{esc(p["flow"])}</p></li>'
            for p in ps
        ]
        return "\n".join(out), len(ps)

    an, n_an = items("anthropic")
    lab, n_lab = items("lab")
    return (
        HEAD.format(title="논문 스터디", desc="매일 공부한 논문을 한 장씩 정리한 목록", css=CSS)
        + f"""<body>
<main>
<a class="back" href="../">← 손으로 쓴 공부 노트</a>
<h1 style="margin-top:28px">논문 스터디</h1>
<p class="meta" style="margin-top:8px">질문 → 한 일 → 알게 된 것 → 말할 수 없는 것</p>
<h2>Anthropic 연구 <small>{n_an}편</small></h2>
<ol class="list">
{an}
</ol>
<h2>연구실 논문 <small>{n_lab}편</small></h2>
<ol class="list">
{lab}
</ol>
<p class="meta" style="margin-top:40px"><a href="https://github.com/Zika1541/moonki-study-notes">GitHub 저장소</a></p>
</main>
</body>
</html>
"""
    )


def main():
    papers = json.load(open(os.path.join(ROOT, "papers.json"), encoding="utf-8"))
    for p in papers:
        assert len(p["cards"]) == 4, p["id"]
        with open(os.path.join(ROOT, p["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(make_page(p))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(make_index(papers))
    print(f"{len(papers)}편 생성 완료")


if __name__ == "__main__":
    main()
