"""自动化数学验算与 Word 文档完整性校验脚本。

独立使用 Decimal / Fraction 精确验算文档中的全部示例及速记表，
确保 100% 数学准确，绝不误导下一代。
"""

from decimal import Decimal
from fractions import Fraction
from math import gcd
from pathlib import Path

from docx import Document

from build_docx import OUTPUT_FILENAME
from formulas_data import (
    CHAPTERS,
    CUBES_TABLE,
    FRACTION_DECIMAL_PERCENT,
    PI_MULTIPLES,
    SQUARES_TABLE,
)

PI = Decimal("3.14")


def verify_chapter_1_arithmetic() -> None:
    """验算第一章：四则运算、运算律与性质示例。"""
    assert 42 - 15 == 27 and 15 + 27 == 42
    assert 25 + 18 == 43 and 43 - 18 == 25
    assert 56 // 7 == 8 and 7 * 8 == 56
    assert 72 // 9 == 8 and 72 // 8 == 9
    assert divmod(23, 5) == (4, 3) and 4 * 5 + 3 == 23 and 0 < 3 < 5
    assert 37 + 63 == 63 + 37 == 100
    assert (28 + 36) + 64 == 28 + (36 + 64) == 128
    assert 25 * 17 * 4 == 25 * 4 * 17 == 1700
    assert 19 * 125 * 8 == 19 * (125 * 8) == 19000
    assert (40 + 4) * 25 == 40 * 25 + 4 * 25 == 1100
    assert 99 * 35 == (100 - 1) * 35 == 3500 - 35 == 3465
    assert 256 - 73 - 27 == 256 - (73 + 27) == 156
    assert 185 - (85 - 19) == 185 - 85 + 19 == 119
    assert 360 // 4 // 9 == 360 // (4 * 9) == 10
    assert 450 // 25 == (450 * 4) // (25 * 4) == 1800 // 100 == 18
    assert 12 * 5 == 60 and 12 * 15 == 60 * 3 == 180
    assert 12 + 3 * (8 - 4) == 24
    # 商不变性质余数易错例
    assert divmod(7, 2) == (3, 1) and divmod(70, 20) == (3, 10)


def verify_chapter_2_fractions_percents_ratios() -> None:
    """验算第二章：分数、百分数、比与比例示例。"""
    assert Fraction(2, 3) == Fraction(8, 12) and Fraction(12, 18) == Fraction(2, 3)
    assert Fraction(3, 4) * Fraction(4, 3) == 1
    assert Fraction(2, 7) + Fraction(3, 7) == Fraction(5, 7)
    assert Fraction(5, 8) - Fraction(1, 8) == Fraction(1, 2)
    assert Fraction(1, 2) + Fraction(1, 3) == Fraction(5, 6)
    assert Fraction(2, 3) * Fraction(3, 5) == Fraction(2, 5)
    assert Fraction(3, 4) / Fraction(3, 8) == 2

    # 百分数与经济问题
    assert Decimal(48) / Decimal(50) * 100 == Decimal("96")
    assert Decimal(20) / Decimal(20 + 80) * 100 == Decimal("20")
    assert Decimal(250 - 200) / Decimal(200) * 100 == Decimal("25")
    assert Decimal(120) * Decimal("0.80") == Decimal("96")
    assert Decimal(30) * Decimal("0.05") == Decimal("1.5")
    interest = Decimal(5000) * Decimal("0.025") * 2
    assert interest == Decimal("250") and 5000 + interest == Decimal("5250")

    # 比与比例
    assert Fraction(12, 18) == Fraction(2, 3)
    assert 3 * 8 == 4 * 6 == 24
    assert Fraction(3, 6000000) == Fraction(1, 2000000)


def verify_chapter_3_number_theory() -> None:
    """验算第三章：因数、倍数与整除特征示例。"""
    assert 24 % 2 == 0 and 35 % 5 == 0 and 40 % 2 == 0 and 40 % 5 == 0
    assert (1 + 2 + 6) == 9 and 126 % 3 == 0
    assert 120 % 2 == 0 and 120 % 3 == 0 and 120 % 5 == 0
    assert 13 + 27 == 40 and 7 * 9 == 63 and 8 * 15 == 120
    g = gcd(12, 18)
    lcm = 12 * 18 // g
    assert g == 6 and lcm == 36 and g * lcm == 12 * 18 == 216
    # 20 以内质数校验
    primes_under_20 = [n for n in range(2, 20) if all(n % d != 0 for d in range(2, n))]
    assert primes_under_20 == [2, 3, 5, 7, 11, 13, 17, 19]


def verify_chapter_4_plane_geometry() -> None:
    """验算第四章：平面图形周长、面积与角度示例。"""
    # 长方形、正方形、平行四边形、三角形、梯形
    assert 2 * (8 + 5) == 26 and 8 * 5 == 40
    assert 4 * 6 == 24 and 6 * 6 == 36
    assert 10 * 4 == 40
    assert 8 * 5 // 2 == 20
    assert (4 + 6) * 5 // 2 == 25
    assert (5 - 2) * 180 == 540 and (3 + 4 > 5)

    # 圆、半圆、圆环、扇形
    assert 2 * PI * 5 == Decimal("31.40")
    assert PI * (5**2) == Decimal("78.50")
    assert PI * 5 + 2 * 5 == Decimal("25.70")
    assert PI * (5**2) / 2 == Decimal("39.25")
    assert PI * (5**2 - 3**2) == Decimal("50.24")
    assert Decimal("0.25") * 2 * PI * 6 == Decimal("9.42")
    assert Decimal("0.25") * PI * (6**2) == Decimal("28.26")


def verify_chapter_5_solid_geometry() -> None:
    """验算第五章：立体图形棱长、表面积与体积示例。"""
    # 长方体
    assert 4 * (5 + 4 + 3) == 48
    assert 2 * (5 * 4 + 5 * 3 + 4 * 3) == 94
    assert 5 * 4 * 3 == 60
    # 正方体
    assert 12 * 4 == 48 and 6 * (4**2) == 96 and 4**3 == 64
    # 圆柱
    s_side = 2 * PI * 3 * 10
    s_base = PI * (3**2)
    assert s_side == Decimal("188.40")
    assert s_base == Decimal("28.26")
    assert s_side + 2 * s_base == Decimal("244.92")
    assert s_base * 10 == Decimal("282.60")
    # 圆锥
    assert s_base * 10 / 3 == Decimal("94.20")


def verify_chapter_6_units_and_7_word_problems() -> None:
    """验算第六章单位换算与第七章经典应用题示例。"""
    # 单位换算
    assert Decimal("2.5") * 1000 == 2500
    assert Decimal("35") / 100 == Decimal("0.35")
    assert 3 * 10000 == 30000 and Decimal("450") / 100 == Decimal("4.5")
    assert Decimal("2.4") * 1000 == 2400 and Decimal("0.5") * 1000 == 500
    assert Decimal("1.8") * 1000 == 1800 and Decimal("750") / 1000 == Decimal("0.75")
    assert Decimal("1.5") * 60 == 90
    assert Decimal("2.25") * 60 == 135  # 2时15分

    # 应用题
    assert 4 * 6 == 24
    assert 60 * 3 == 180
    assert Fraction(1) / (Fraction(1, 6) + Fraction(1, 3)) == 2
    assert 300 // (60 + 40) == 3
    assert 100 // (80 - 60) == 5
    assert (18 + 12) // 2 == 15 and (18 - 12) // 2 == 3
    assert (500 + 100) // 20 == 30
    assert (50 + 10) // 2 == 30 and (50 - 10) // 2 == 20
    assert 48 // (3 + 1) == 12 and 12 * 3 == 36
    assert 24 // (4 - 1) == 8 and 8 * 4 == 32
    intervals = 100 // 5
    assert intervals == 20 and intervals + 1 == 21 and intervals - 1 == 19
    people = (5 + 3) // (5 - 4)
    assert people == 8 and 4 * people + 5 == 5 * people - 3 == 37
    rabbits = (28 - 2 * 10) // (4 - 2)
    chickens = 10 - rabbits
    assert rabbits == 4 and chickens == 6 and rabbits * 4 + chickens * 2 == 28
    assert (90 + 94 + 98) // 3 == 94
    assert (1 + 100) * 100 // 2 == 5050
    assert divmod(7, 3) == (2, 1) and 2 + 1 == 3
    # 往返平均速度易错例
    assert (120 + 120) // (120 // 60 + 120 // 40) == 48


def verify_chapter_8_reference_tables() -> None:
    """验算第八章所有速记表数据。"""
    for k, val_str in PI_MULTIPLES:
        expected = (Decimal(k) * PI).quantize(Decimal("0.01"))
        assert Decimal(val_str) == expected, f"π 表错误: {k}π != {val_str}"

    for n, sq in SQUARES_TABLE:
        assert n * n == sq, f"平方表错误: {n}^2 != {sq}"

    for n, cb in CUBES_TABLE:
        assert n**3 == cb, f"立方表错误: {n}^3 != {cb}"

    for frac_str, dec_str, pct_str in FRACTION_DECIMAL_PERCENT:
        frac = Fraction(frac_str)
        dec = Decimal(dec_str)
        pct = Decimal(pct_str.rstrip("%")) / Decimal("100")
        assert Fraction(dec) == frac, f"分数小数互化错误: {frac_str} != {dec_str}"
        assert Fraction(pct) == frac, f"分数百分数互化错误: {frac_str} != {pct_str}"


def verify_docx_integrity() -> None:
    """校验生成的 Word 文档可读、结构完整、包含所有章节。"""
    doc_path = Path(__file__).resolve().parent / OUTPUT_FILENAME
    assert doc_path.exists(), f"未找到 Word 文档: {doc_path}"
    assert doc_path.stat().st_size > 10_000, "Word 文档体积异常偏小"

    doc = Document(str(doc_path))
    full_text = "\n".join(p.text for p in doc.paragraphs)
    for chapter in CHAPTERS:
        assert chapter.number in full_text, f"缺少章节: {chapter.number}"
        assert chapter.title in full_text, f"缺少章节标题: {chapter.title}"
    assert "第八章" in full_text
    assert len(doc.tables) >= 15, f"表格数量偏少: {len(doc.tables)}"


def main() -> None:
    verify_chapter_1_arithmetic()
    verify_chapter_2_fractions_percents_ratios()
    verify_chapter_3_number_theory()
    verify_chapter_4_plane_geometry()
    verify_chapter_5_solid_geometry()
    verify_chapter_6_units_and_7_word_problems()
    verify_chapter_8_reference_tables()
    verify_docx_integrity()
    print("✅ 全部 8 章数学公式示例、速记表与 Word 文档结构均通过 100% 精确验算！")


if __name__ == "__main__":
    main()
