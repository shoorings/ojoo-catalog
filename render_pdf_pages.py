"""
PDF -> images/pageNN.png 변환 스크립트.
소스 PDF가 바뀌면 이 파일만 다시 실행하면 됩니다: python render_pdf_pages.py
(사전 준비: python -m pip install pymupdf)

이 PDF는 표지(1p)/뒤표지(1p)는 단면, 내지(2~8p)는 A4 두 장을 이어붙인
가로 스프레드로 되어 있어서, 각 스프레드를 좌/우로 잘라 16개의 개별
카탈로그 페이지로 만듭니다.
"""
import fitz
import os

SRC = os.path.join(os.path.dirname(__file__), "오주산업_260628_ver.4.pdf")
OUT = os.path.join(os.path.dirname(__file__), "images")
os.makedirs(OUT, exist_ok=True)

doc = fitz.open(SRC)
zoom = 2.0
mat = fitz.Matrix(zoom, zoom)

plan = [(1, 0, None)]  # cover
spread_pdf_idx = [1, 2, 3, 4, 5, 6, 7]  # 0-based indices of PDF pages 2..8 (spreads)
catalog_page = 2
for idx in spread_pdf_idx:
    r = doc[idx].rect
    half_w = r.width / 2
    left_rect = fitz.Rect(r.x0, r.y0, r.x0 + half_w, r.y1)
    right_rect = fitz.Rect(r.x0 + half_w, r.y0, r.x1, r.y1)
    plan.append((catalog_page, idx, left_rect)); catalog_page += 1
    plan.append((catalog_page, idx, right_rect)); catalog_page += 1
plan.append((16, 8, None))  # back cover

for cat_num, pdf_idx, clip in plan:
    pix = doc[pdf_idx].get_pixmap(matrix=mat, clip=clip, colorspace=fitz.csRGB, alpha=False)
    pix.save(os.path.join(OUT, f"page{cat_num:02d}.png"))
    print(f"page{cat_num:02d}.png  <-  PDF p.{pdf_idx + 1}")

print("done")
