#!/usr/bin/env python3
"""논문 스터디 시각 자료 생성기.

study/papers.json 에 논문 한 편을 추가한 뒤 저장소 루트에서
    python3 study/build.py
를 실행하면 아래가 만들어진다(덮어씀).
  - study/index.html     : 모든 논문 목록 페이지(제목을 누르면 그 논문의 서문 판으로 감)
  - study/<id>.html      : 서문 판. 훈민정음 세종 서문 짜임(현실·문제·까닭·한 일·결과 + 한계)으로
                           논문을 다섯 마디로 줄인 한 장. 아래에 GitHub 노트·깨달음·원문 링크.
  study/img/<id>.jpg 가 있으면(사용자 요청 12-13~14: 결과를 한눈에 보여 주는 흑백 AI 사진)
  목록 오른쪽 썸네일(papers.json 의 hannun '한눈 문구'를 얹음)과 서문 판 제목 아래에 넣는다.
논문별 페이지는 노트를 되풀이하던 옛 한 장 페이지를 12-13에 폐지했고, 같은 날 사용자 요청으로
서문 판만 논문별 페이지로 허용했다. 짜임 규칙은 study/SEOMUN.md.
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
.ph{position:relative;display:block;margin:14px 0 0;text-decoration:none;color:#fff}
.ph img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;filter:grayscale(1)}
.ph span{position:absolute;left:0;right:0;bottom:0;padding:48px 18px 14px;font-size:24px;line-height:1.35;font-weight:700;letter-spacing:-.01em;background:linear-gradient(transparent,rgba(0,0,0,.85))}
ol.list li.has-ph p.fl{font-size:15px;color:var(--mute);margin-top:10px}
figure.photo{margin:30px 0 0}
figure.photo img{display:block;width:100%;height:auto;filter:grayscale(1)}
figure.photo figcaption{font-size:12px;color:var(--mute);margin-top:8px}
@media (max-width:560px){.ph span{font-size:18px;padding:36px 12px 10px}}
.seomun{margin:36px 0 0}
.seomun p{display:grid;grid-template-columns:4.2em 1fr;gap:0 12px;margin:0 0 10px;font-size:19px;line-height:1.75}
.seomun p span{font-size:13px;color:var(--mute);padding-top:5px}
.seomun p.last{margin-top:26px}
ul.more{list-style:none;padding:0;margin:0}
ul.more li{margin:0 0 8px}
@media (max-width:480px){.seomun p{grid-template-columns:1fr}.seomun p span{padding-top:0}}
ol.list{list-style:none;padding:0;margin:0}
ol.list li{padding:22px 0;border-top:1px solid var(--rule)}
ol.list li:last-child{border-bottom:1px solid var(--rule)}
ol.list a{font-size:19px;font-weight:700;text-decoration:none}
ol.list a:hover{text-decoration:underline}
ol.list p{margin:4px 0 0}
h2{font-size:20px;font-weight:700;margin:48px 0 12px}
h2 small{font-size:14px;font-weight:400;color:var(--mute);margin-left:6px}
.wide{max-width:1240px;margin:0 auto;padding:0 22px;display:grid;grid-template-columns:minmax(0,640px) minmax(0,1fr);gap:0 56px;align-items:start}
.wide main{max-width:none;margin:0;padding-left:0;padding-right:0}
.side{position:sticky;top:24px;padding:56px 0 40px}
.side p{font-size:13px;color:var(--mute);margin:0 0 8px}
.side iframe{display:block;width:100%;height:min(860px,calc(100vh - 110px));border:0;border-radius:10px;background:#0c0f16}
@media (max-width:1100px){.wide{display:block;max-width:680px}.side{position:static;padding:0 0 60px}.side iframe{height:820px}}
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


def make_index(papers):
    def items(track):
        ps = sorted([p for p in papers if p["track"] == track], key=lambda p: p["date"], reverse=True)
        out = []
        for p in ps:
            body = (f'<p class="meta">{esc(p["date"])} · {esc(p["where"])}</p>'
                    f'<a href="{esc(p["id"])}.html">{esc(p["title"])}</a>'
                    f'<p>{esc(p["flow"])}</p>')
            if has_photo(p):
                # 사용자 요청(12-14): 사진이 글보다 먼저 보이게 제목 바로 밑에 크게, 한 줄 흐름은 그 아래 작게
                cap = f'<span>{esc(p["hannun"])}</span>' if p.get("hannun") else ""
                out.append(f'<li class="has-ph"><p class="meta">{esc(p["date"])} · {esc(p["where"])}</p>'
                           f'<a href="{esc(p["id"])}.html">{esc(p["title"])}</a>'
                           f'<a class="ph" href="{esc(p["id"])}.html" aria-label="{esc(p["title"])}">'
                           f'<img src="img/{esc(p["id"])}.jpg" alt="" loading="lazy">{cap}</a>'
                           f'<p class="fl">{esc(p["flow"])}</p></li>')
            else:
                out.append(f'<li>{body}</li>')
        return "\n".join(out), len(ps)

    an, n_an = items("anthropic")
    lab, n_lab = items("lab")
    return (
        HEAD.format(title="논문 스터디", desc="매일 공부한 논문을 한 장씩 정리한 목록", css=CSS)
        + f"""<body>
<main>
<a class="back" href="../">← 손으로 쓴 공부 노트</a>
<h1 style="margin-top:28px">논문 스터디</h1>
<p class="meta" style="margin-top:8px">제목을 누르면 훈민정음 서문 짜임으로 줄인 다섯 마디가 열리고, 그 아래에서 노트로 넘어갈 수 있다.</p>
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


def has_photo(p):
    """study/img/<id>.jpg(AI로 만든 흑백 사진)가 있으면 목록 썸네일과 서문 판에 넣는다."""
    return os.path.exists(os.path.join(ROOT, "img", p["id"] + ".jpg"))


MADI = ["현실", "문제", "까닭", "한 일", "결과"]


def make_page(p):
    s = p["seomun"]
    lines = "\n".join(f'<p><span>{MADI[i]}</span>{esc(t)}</p>' for i, t in enumerate(s["madi"]))
    more = [("정리 노트", REPO_URL + p["note"])]
    if p.get("insights"):
        more.append(("공부 후 깨달음", REPO_URL + p["insights"]))
    if p.get("extra"):
        more.append((p["extra"]["label"], p["extra"]["href"]))
    if p.get("learning"):
        more.append(("학습 과정 분석", REPO_URL + p["learning"]))
    more.append(("원문", p["source"]))
    more_html = "\n".join(f'<li><a href="{esc(h)}">{esc(l)}</a></li>' for l, h in more)
    kind = f'<p class="kind">{esc(p["kind"])}</p>' if p.get("kind") else ""
    photo = (f'<figure class="photo"><img src="img/{esc(p["id"])}.jpg" alt="{esc(p.get("hannun", ""))}">'
             f'<figcaption>AI로 만든 이미지 · {esc(p.get("hannun", ""))}</figcaption></figure>') if has_photo(p) else ""
    # 사용자 요청(12-19, 시험): 넓은 화면에서 서문 판 오른쪽 빈자리에 방법 흐름 그림을 붙인다.
    # papers.json 의 side_flow(저장소 기준 경로)가 있는 논문만. 좁은 화면에선 서문 아래로 내려간다.
    side = ""
    if p.get("side_flow"):
        side = (f'<aside class="side"><p>방법 흐름 그림 · 저절로 넘어감 · '
                f'<a href="../{esc(p["side_flow"])}">크게 보기</a></p>'
                f'<iframe src="../{esc(p["side_flow"])}" title="방법 흐름 그림" loading="lazy"></iframe></aside>')
    open_wrap, close_wrap = ('<div class="wide">', side + '</div>') if side else ("", "")
    return (
        HEAD.format(title=esc(p["title"]), desc=esc(s["madi"][0]), css=CSS)
        + f"""<body>
{open_wrap}<main>
<a class="back" href="./">← 논문 스터디</a>
<p class="meta" style="margin-top:28px">{esc(p["date"])} · {esc(p["where"])}</p>
<h1>{esc(p["title"])}</h1>
{kind}
{photo}
<div class="seomun">
{lines}
<p class="last"><span>한계</span>{esc(s["hangye"])}</p>
</div>
<hr>
<p class="meta" style="margin-bottom:10px">더 보기</p>
<ul class="more">
{more_html}
</ul>
<p class="meta" style="margin-top:40px">짜임: <a href="{REPO_URL}study/SEOMUN.md">훈민정음 세종 서문 54자</a></p>
</main>{close_wrap}
</body>
</html>
"""
    )


def main():
    papers = json.load(open(os.path.join(ROOT, "papers.json"), encoding="utf-8"))
    for p in papers:
        assert len(p["cards"]) == 4, p["id"]
        assert len(p["seomun"]["madi"]) == 5 and p["seomun"]["hangye"], p["id"]
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(make_index(papers))
    for p in papers:
        with open(os.path.join(ROOT, p["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(make_page(p))
    print(f"{len(papers)}편 생성 완료")


if __name__ == "__main__":
    main()
