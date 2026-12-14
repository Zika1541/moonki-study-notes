#!/usr/bin/env python3
"""서문 판 사진 생성기 (Gemini 이미지 API).

    GEMINI_API_KEY=... python3 study/gen_images.py <image-prompts.md> [id ...]

프롬프트 파일의 '### N. <id> (...)' 절마다 코드 블록 프롬프트로 사진을 만들어
study/img/<id>.jpg(흑백, 가로 1200px)로 저장한다. 이미 있는 파일은 건너뛴다(다시 만들려면 지우고 실행).
그 다음 python3 study/build.py 로 목록·서문 판을 다시 만든다.
무료 등급 키는 이미지 모델 할당량이 0이라 429가 난다(2026-12-14 확인): 결제 연결 필요.
"""
import base64, io, json, os, re, sys, time, urllib.error, urllib.request
from PIL import Image

MODELS = ["gemini-3-pro-image", "gemini-3.1-flash-image"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")


def call(model, prompt):
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "4:3"}}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode(),
        headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"], "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=300))
    for c in d.get("candidates", []):
        for p in c.get("content", {}).get("parts", []):
            if "inlineData" in p:
                return base64.b64decode(p["inlineData"]["data"])
    raise RuntimeError("이미지 없음: " + json.dumps(d)[:300])


def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    want = set(sys.argv[2:])
    os.makedirs(OUT, exist_ok=True)
    for sec in re.split(r"\n### \d+\. ", text)[1:]:
        pid = sec.split()[0]
        prompt = re.search(r"```\n(.+?)\n```", sec, re.S).group(1).strip()
        dst = os.path.join(OUT, pid + ".jpg")
        if (want and pid not in want) or os.path.exists(dst):
            continue
        for model in MODELS:
            try:
                raw = call(model, prompt)
                break
            except urllib.error.HTTPError as e:
                print(pid, model, "HTTP", e.code, e.read().decode()[:200].replace("\n", " "))
        else:
            continue
        im = Image.open(io.BytesIO(raw)).convert("L")
        im.thumbnail((1200, 1200))
        im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)
        print(pid, "저장", model, im.size)
        time.sleep(2)


if __name__ == "__main__":
    main()
