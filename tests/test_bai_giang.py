"""Ràng buộc giữa bài giảng và code: định lý nào cũng có test, đoạn code nào cũng chạy được."""

import contextlib
import io
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PAGES = sorted(DOCS.rglob("*.md"))
STATEMENT = r"(?:Định lý|Mệnh đề|Hệ quả|Bổ đề) ([A-F]\d)\.(\d+)"


def ids(pattern: str, text: str) -> set[str]:
    return {f"{a}_{b}" for a, b in re.findall(pattern, text)}


def test_moi_dinh_ly_deu_co_test_va_nguoc_lai():
    docs = "\n".join(p.read_text() for p in PAGES)
    tests = "\n".join(p.read_text() for p in Path(__file__).parent.glob("test_*.py"))
    stated = ids(rf'!!! theorem "{STATEMENT}', docs)
    tested = ids(r"def test_([A-F]\d)_(\d+)_", tests)
    assert stated == tested
    assert ids(STATEMENT, docs) <= stated, "có chỗ nhắc tới một định lý không tồn tại"


def test_moi_dinh_ly_deu_co_chung_minh():
    for page in PAGES:
        text = page.read_text()
        assert text.count("!!! theorem") == text.count("??? proof"), page.name


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.stem)
def test_doan_code_trong_bai_chay_duoc(page):
    for block in re.findall(r"^```python\n(.*?)^```", page.read_text(), re.S | re.M):
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(block, str(page), "exec"), {})


def test_kata_trong_bai_ton_tai():
    names = set(re.findall(r"def (kata_\w+)", (ROOT / "katas" / "bai_lam.py").read_text()))
    solved = (ROOT / "katas" / "solutions" / "bai_mau.py").read_text()
    assert names == set(re.findall(r"def (kata_\w+)", solved))
    mentioned = {n for p in PAGES for n in re.findall(r"`(kata_\d+_\w+)`", p.read_text())}
    assert mentioned == names


def test_quy_uoc_van_phong():
    for page in [*PAGES, ROOT / "README.X.md"]:
        text = page.read_text()
        assert "\u2014" not in text, f"{page.name}: có gạch ngang dài"
        assert not re.search(r"\btôi\b", text, re.I), f"{page.name}: xưng tôi"


def test_bai_nao_cung_du_ba_lop():
    lessons = [p for p in PAGES if re.match(r"[a-f]-", p.parent.name)]
    assert len(lessons) == 18
    for page in lessons:
        text = page.read_text()
        for part in (
            "!!! predict",
            "!!! theorem",
            "Tại Big Tech",
            "Với công ty nhỏ",
            "Hiểu sai",
            "**(Quyết định)**",
            "Nguồn:",
        ):
            assert part in text, f"{page.name}: thiếu {part}"


def test_bai_tap_nao_cung_co_loi_giai():
    for page in [p for p in PAGES if re.match(r"[a-f]-", p.parent.name)]:
        code = page.parent.name[0].upper() + page.name[1]
        exercises = len(re.findall(r"^\d+\. \*\*\(", page.read_text(), re.M))
        answers = (DOCS / "loi-giai" / f"{code[0].lower()}.md").read_text()
        section = re.search(rf"^## {code}\n(.*?)(?=^## |\Z)", answers, re.S | re.M)
        assert section, f"thiếu lời giải {code}"
        assert len(re.findall(r"^\*\*Bài \d+\.\*\*", section[1], re.M)) == exercises, code


def test_sau_khoi_cong_thuc_co_dong_trong():
    # Thiếu dòng trống sau khối thì công thức có thể không được dựng.
    for page in PAGES:
        lines = [*page.read_text().split("\n"), ""]
        marks = [i for i, x in enumerate(lines) if x.strip() == "$$"]
        assert len(marks) % 2 == 0, page.name
        for end in marks[1::2]:
            assert not lines[end + 1].strip(), (page.name, end + 1)
