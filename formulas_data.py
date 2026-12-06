"""小学数学公式大全（1-6年级）结构化数据模块。

依据《义务教育数学课程标准（2022年版）》及人教版小学数学教材编写，
涵盖数与代数、分数与百分数、比与比例、因数与倍数、平面图形、立体图形、
单位换算、经典应用题以及常用速记表。
"""

from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass(frozen=True)
class FormulaItem:
    """单条数学公式条目。"""

    name: str
    formula: str
    example: str
    grade: str = ""


@dataclass(frozen=True)
class Section:
    """章节下的小节。"""

    title: str
    items: List[FormulaItem]
    tips: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class Chapter:
    """主章节。"""

    number: str
    title: str
    subtitle: str
    sections: List[Section]


CHAPTERS: List[Chapter] = [
    Chapter(
        number="第一章",
        title="数与代数：四则运算、运算律与性质",
        subtitle="1—4年级核心基础，计算提速与验算的根本依据",
        sections=[
            Section(
                title="1.1 加减乘除各部分之间的关系",
                items=[
                    FormulaItem(
                        name="加法关系",
                        formula="加数 + 加数 = 和\n一个加数 = 和 − 另一个加数",
                        example="若 15 + □ = 42，则 □ = 42 − 15 = 27",
                        grade="1—4年级",
                    ),
                    FormulaItem(
                        name="减法关系",
                        formula="被减数 − 减数 = 差\n减数 = 被减数 − 差\n被减数 = 差 + 减数",
                        example="若 □ − 18 = 25，则 □ = 25 + 18 = 43",
                        grade="1—4年级",
                    ),
                    FormulaItem(
                        name="乘法关系",
                        formula="因数 × 因数 = 积\n一个因数 = 积 ÷ 另一个因数（因数 ≠ 0）",
                        example="若 7 × □ = 56，则 □ = 56 ÷ 7 = 8",
                        grade="2—4年级",
                    ),
                    FormulaItem(
                        name="除法关系（整除）",
                        formula="被除数 ÷ 除数 = 商（除数 ≠ 0）\n除数 = 被除数 ÷ 商\n被除数 = 商 × 除数",
                        example="若 72 ÷ □ = 9，则 □ = 72 ÷ 9 = 8",
                        grade="2—4年级",
                    ),
                    FormulaItem(
                        name="有余数的除法",
                        formula="被除数 = 商 × 除数 + 余数\n（前提：0 < 余数 < 除数）",
                        example="23 ÷ 5 = 4 …… 3\n验算：4 × 5 + 3 = 23，且 3 < 5",
                        grade="2—4年级",
                    ),
                ],
                tips=[
                    "0 不能作除数！任何非 0 数除以 0 都没有意义；0 除以任何非 0 数都等于 0。",
                    "有余数的除法中，余数一定要严格小于除数。",
                ],
            ),
            Section(
                title="1.2 五大运算定律",
                items=[
                    FormulaItem(
                        name="加法交换律",
                        formula="a + b = b + a",
                        example="37 + 63 = 63 + 37 = 100",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="加法结合律",
                        formula="(a + b) + c = a + (b + c)",
                        example="(28 + 36) + 64 = 28 + (36 + 64) = 128",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="乘法交换律",
                        formula="a × b = b × a",
                        example="25 × 17 × 4 = 25 × 4 × 17 = 1700",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="乘法结合律",
                        formula="(a × b) × c = a × (b × c)",
                        example="19 × 125 × 8 = 19 × (125 × 8) = 19000",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="乘法分配律",
                        formula="(a + b) × c = a × c + b × c\n拓展：(a − b) × c = a × c − b × c",
                        example="(40 + 4) × 25 = 40×25 + 4×25 = 1100\n99 × 35 = (100−1)×35 = 3500−35 = 3465",
                        grade="4年级",
                    ),
                ],
                tips=[
                    "凑整黄金搭档：25 × 4 = 100，125 × 8 = 1000，2 × 5 = 10。",
                    "注意区分：乘法结合律只有乘号，乘法分配律既有乘号又有加（或减）号。",
                ],
            ),
            Section(
                title="1.3 常用运算性质与变化规律",
                items=[
                    FormulaItem(
                        name="减法的性质",
                        formula="a − b − c = a − (b + c)\na − (b − c) = a − b + c",
                        example="256 − 73 − 27 = 256 − (73 + 27) = 156\n185 − (85 − 19) = 185 − 85 + 19 = 119",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="除法的性质",
                        formula="a ÷ b ÷ c = a ÷ (b × c)\n（b ≠ 0，c ≠ 0）",
                        example="360 ÷ 4 ÷ 9 = 360 ÷ (4 × 9) = 10",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="商不变的性质",
                        formula="被除数和除数同时乘或除以相同的数（0除外），商不变",
                        example="450 ÷ 25 = (450×4) ÷ (25×4) = 1800 ÷ 100 = 18",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="积的变化规律",
                        formula="一个因数不变，另一个因数乘（或除以）几（0除外），积也乘（或除以）几",
                        example="已知 12 × 5 = 60，则 12 × 15 = 60 × 3 = 180",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="四则混合运算顺序",
                        formula="1. 同级运算：从左往右依次计算\n2. 两级运算：先算乘除，后算加减\n3. 有括号：先小括号 ( )，再中括号 [ ]",
                        example="12 + 3 × (8 − 4) = 12 + 3 × 4 = 12 + 12 = 24",
                        grade="2—4年级",
                    ),
                ],
                tips=[
                    "【高频易错】商不变性质用于有余数除法时：商不变，但余数会跟着同时乘或除以相同的数！例如 7 ÷ 2 = 3 …… 1，同时乘 10 后 70 ÷ 20 = 3 …… 10（余数是 10 不是 1）。",
                    "除法没有“分配律”：a ÷ (b + c) ≠ a ÷ b + a ÷ c！",
                ],
            ),
        ],
    ),
    Chapter(
        number="第二章",
        title="分数、小数、百分数与比和比例",
        subtitle="5—6年级核心内容，衔接中学代数的关键桥梁",
        sections=[
            Section(
                title="2.1 分数的概念与四则运算法则",
                items=[
                    FormulaItem(
                        name="分数与除法的关系",
                        formula="a ÷ b = a/b（b ≠ 0）",
                        example="3 ÷ 5 = 3/5；把 3 米绳子平均分 5 段，每段 3/5 米",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="分数的基本性质",
                        formula="分子和分母同时乘或除以相同的数（0除外），分数大小不变",
                        example="2/3 = (2×4)/(3×4) = 8/12；12/18 = 2/3",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="倒数",
                        formula="乘积是 1 的两个数互为倒数\na 的倒数是 1/a（a ≠ 0）",
                        example="3/4 × 4/3 = 1，故 3/4 与 4/3 互为倒数\n1 的倒数是 1；0 没有倒数",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="同分母分数加减法",
                        formula="a/c ± b/c = (a ± b)/c（c ≠ 0）",
                        example="2/7 + 3/7 = 5/7；5/8 − 1/8 = 4/8 = 1/2",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="异分母分数加减法",
                        formula="先通分（找最小公倍数作公分母），再按同分母加减计算",
                        example="1/2 + 1/3 = 3/6 + 2/6 = 5/6",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="分数乘法",
                        formula="a/b × c/d = (a × c)/(b × d)（b, d ≠ 0）",
                        example="2/3 × 3/5 = 6/15 = 2/5（先约分更简便）",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="分数除法",
                        formula="a/b ÷ c/d = a/b × d/c（b, c, d ≠ 0）\n除以一个非 0 数等于乘它的倒数",
                        example="3/4 ÷ 3/8 = 3/4 × 8/3 = 2",
                        grade="6年级",
                    ),
                ],
                tips=[
                    "分数计算的最终结果必须化成最简分数（分子、分母互质）。",
                    "求一个数的几分之几是多少，用乘法；已知一个数的几分之几是多少求这个数，用除法（或列方程）。",
                ],
            ),
            Section(
                title="2.2 百分数与生活经济公式",
                items=[
                    FormulaItem(
                        name="常见百分率",
                        formula="合格率 = 合格产品数 ÷ 产品总数 × 100%\n出勤率 = 实到人数 ÷ 应到人数 × 100%\n发芽率 = 发芽数 ÷ 试验总数 × 100%",
                        example="加工 50 个零件有 48 个合格：\n合格率 = 48 ÷ 50 × 100% = 96%",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="浓度（含盐/含糖率）",
                        formula="含盐率 = 盐的质量 ÷ 盐水质量 × 100%\n（盐水质量 = 盐 + 水）",
                        example="20 克盐放入 80 克水中：\n含盐率 = 20 ÷ (20 + 80) × 100% = 20%",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="增长率 / 降幅",
                        formula="增减幅度 = |现量 − 原量| ÷ 原量 × 100%",
                        example="原价 200 元涨到 250 元：\n涨幅 = (250 − 200) ÷ 200 × 100% = 25%",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="折扣与成数",
                        formula="现价 = 原价 × 折扣\n原价 = 现价 ÷ 折扣\n（八折 = 80%，三成五 = 35%）",
                        example="原价 120 元打八折：\n现价 = 120 × 80% = 96 元",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="税率与应纳税额",
                        formula="应纳税额 = 应纳税部分收入 × 税率",
                        example="营业额中 30 万元按 5% 纳税：\n应纳税额 = 30 × 5% = 1.5 万元",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="利息与本息和",
                        formula="利息 = 本金 × 利率 × 存期\n本息和 = 本金 + 利息",
                        example="存 5000 元，年利率 2.5%，存 2 年：\n利息 = 5000 × 2.5% × 2 = 250 元\n到期共取回 5000 + 250 = 5250 元",
                        grade="6年级",
                    ),
                ],
                tips=[
                    "百分数只表示两个数的倍比关系，后面绝对不能带单位名称！",
                    "合格率、出勤率、发芽率、出粉率等最高不超过 100%；增长率可以超过 100%。",
                    "计算利息时，利率与存期的时间单位必须一致（年利率配年，月利率配月）。",
                ],
            ),
            Section(
                title="2.3 比、比例与比例尺",
                items=[
                    FormulaItem(
                        name="比的基本性质",
                        formula="比的前项和后项同时乘或除以相同的数（0除外），比值不变",
                        example="12 : 18 = (12÷6) : (18÷6) = 2 : 3",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="比例的基本性质",
                        formula="若 a : b = c : d（b, d ≠ 0），\n则 a × d = b × c（外项积 = 内项积）",
                        example="若 3 : 4 = 6 : x，则 3x = 4 × 6 = 24，x = 8",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="正比例关系",
                        formula="y / x = k（k 一定且 x ≠ 0）\n两种相关联的量，比值一定",
                        example="单价一定时，总价 ÷ 数量 = 单价（正比例）",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="反比例关系",
                        formula="x × y = k（k 一定）\n两种相关联的量，乘积一定",
                        example="路程一定时，速度 × 时间 = 路程（反比例）",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="比例尺",
                        formula="比例尺 = 图上距离 : 实际距离\n图上距离 = 实际距离 × 比例尺\n实际距离 = 图上距离 ÷ 比例尺",
                        example="图上 3cm 表示实际 60km（6000000cm）：\n比例尺 = 3 : 6000000 = 1 : 2000000",
                        grade="6年级",
                    ),
                ],
                tips=[
                    "计算比例尺时，图上距离和实际距离的单位必须先统一（如都化成厘米），且比例尺本身不带单位。",
                ],
            ),
        ],
    ),
    Chapter(
        number="第三章",
        title="因数、倍数与数的整除特征",
        subtitle="5年级数论基础，通分、约分与巧算的利器",
        sections=[
            Section(
                title="3.1 整除特征、质合数与公因数/公倍数",
                items=[
                    FormulaItem(
                        name="2、5 的倍数特征",
                        formula="2 的倍数：个位是 0、2、4、6、8（偶数）\n5 的倍数：个位是 0 或 5",
                        example="24 是 2 的倍数；35 是 5 的倍数；40 同时是 2 和 5 的倍数",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="3 的倍数特征",
                        formula="各位上数字之和是 3 的倍数，这个数就是 3 的倍数",
                        example="126：1 + 2 + 6 = 9，9 是 3 的倍数，所以 126 是 3 的倍数",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="同时是 2、3、5 的倍数",
                        formula="个位是 0，且各位数字之和是 3 的倍数（即 30 的倍数）",
                        example="最小的三位数是 120（个位 0，1+2+0=3）",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="质数与合数",
                        formula="质数：只有 1 和它本身两个因数\n合数：除了 1 和它本身还有别的因数",
                        example="最小质数是 2（唯一偶质数）；最小合数是 4\n1 既不是质数，也不是合数",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="奇偶性规律",
                        formula="奇 ± 奇 = 偶；偶 ± 偶 = 偶；奇 ± 偶 = 奇\n奇 × 奇 = 奇；偶 × 任意整数 = 偶",
                        example="13 + 27 = 40（偶）；7 × 9 = 63（奇）；8 × 15 = 120（偶）",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="最大公因数与最小公倍数",
                        formula="两个正整数 a、b：\n最大公因数 × 最小公倍数 = a × b",
                        example="12 和 18：最大公因数是 6，最小公倍数是 36\n验算：6 × 36 = 216 = 12 × 18",
                        grade="5年级",
                    ),
                ],
                tips=[
                    "20 以内的质数共 8 个（必背）：2、3、5、7、11、13、17、19。",
                    "互质的两个数（最大公因数为 1），它们的最小公倍数就是它们的乘积（如 4 和 9 的最小公倍数是 36）。",
                ],
            ),
        ],
    ),
    Chapter(
        number="第四章",
        title="平面图形的周长、面积与角度公式",
        subtitle="3—6年级几何核心（注：以下计算中 π 均取近似值 3.14）",
        sections=[
            Section(
                title="4.1 直线型平面图形",
                items=[
                    FormulaItem(
                        name="长方形（长 a，宽 b）",
                        formula="周长：C = 2(a + b)\n面积：S = a × b\n逆推：a = S ÷ b，a + b = C ÷ 2",
                        example="长 8cm，宽 5cm：\nC = 2×(8+5) = 26cm\nS = 8×5 = 40cm²",
                        grade="3年级",
                    ),
                    FormulaItem(
                        name="正方形（边长 a）",
                        formula="周长：C = 4a\n面积：S = a × a = a²\n逆推：a = C ÷ 4",
                        example="边长 6cm：\nC = 4×6 = 24cm\nS = 6×6 = 36cm²",
                        grade="3年级",
                    ),
                    FormulaItem(
                        name="平行四边形（底 a，高 h）",
                        formula="面积：S = a × h\n逆推：a = S ÷ h，h = S ÷ a",
                        example="底 10cm，对应高 4cm：\nS = 10×4 = 40cm²",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="三角形（底 a，高 h）",
                        formula="面积：S = a × h ÷ 2\n逆推：a = 2S ÷ h，h = 2S ÷ a",
                        example="底 8cm，对应高 5cm：\nS = 8×5÷2 = 20cm²",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="梯形（上底 a，下底 b，高 h）",
                        formula="面积：S = (a + b) × h ÷ 2\n逆推：h = 2S ÷ (a + b)",
                        example="上底 4cm，下底 6cm，高 5cm：\nS = (4+6)×5÷2 = 25cm²",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="三角形边角性质与多边形内角和",
                        formula="三角形内角和 = 180°\n三角形任意两边之和 > 第三边\nn 边形内角和 = (n − 2) × 180°（n ≥ 3）",
                        example="五边形内角和 = (5 − 2) × 180° = 540°\n长度为 3、4、5 的线段能围成三角形（3+4>5）",
                        grade="4年级",
                    ),
                ],
                tips=[
                    "平行四边形、三角形的面积计算中，底和高必须互相垂直且一一对应！",
                    "已知三角形或梯形面积求底或高时，切记先把面积乘 2（2S），再除以高或底。",
                ],
            ),
            Section(
                title="4.2 曲线型平面图形（圆、半圆、圆环、扇形）",
                items=[
                    FormulaItem(
                        name="圆（半径 r，直径 d）",
                        formula="d = 2r，r = d ÷ 2\n周长：C = πd = 2πr\n面积：S = πr²",
                        example="r = 5cm：\nd = 10cm，C = 2×3.14×5 = 31.4cm\nS = 3.14×5² = 78.5cm²",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="半圆（半径 r，直径 d）",
                        formula="半圆周长：C半 = πr + 2r = πr + d\n半圆面积：S半 = πr² ÷ 2",
                        example="r = 5cm：\nC半 = 3.14×5 + 2×5 = 25.7cm\nS半 = 3.14×5²÷2 = 39.25cm²",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="圆环（外半径 R，内半径 r）",
                        formula="面积：S环 = πR² − πr² = π(R² − r²)",
                        example="R = 5cm，r = 3cm：\nS环 = 3.14×(5²−3²) = 3.14×16 = 50.24cm²",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="扇形（半径 r，圆心角 n°）",
                        formula="弧长：l = (n/360) × 2πr\n面积：S = (n/360) × πr²",
                        example="r = 6cm，n = 90°：\nl = (90/360)×2×3.14×6 = 9.42cm\nS = (90/360)×3.14×6² = 28.26cm²",
                        grade="6年级",
                    ),
                ],
                tips=[
                    "【高频易错】半圆的周长 ≠ 圆周长的一半！半圆周长必须加上一条直径（πr + 2r）。",
                    "圆的半径扩大到原来的 k 倍，直径和周长扩大到原来的 k 倍，面积扩大到原来的 k² 倍。",
                ],
            ),
        ],
    ),
    Chapter(
        number="第五章",
        title="立体图形的棱长、表面积与体积公式",
        subtitle="5—6年级空间与几何核心（π 取 3.14）",
        sections=[
            Section(
                title="5.1 长方体、正方体、圆柱与圆锥",
                items=[
                    FormulaItem(
                        name="长方体（长 a，宽 b，高 h）",
                        formula="棱长总和：L = 4(a + b + h)\n表面积：S表 = 2(ab + ah + bh)\n体积：V = a × b × h = S底 × h",
                        example="长 5cm，宽 4cm，高 3cm：\nL = 4×(5+4+3) = 48cm\nS表 = 2×(20+15+12) = 94cm²\nV = 5×4×3 = 60cm³",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="正方体（棱长 a）",
                        formula="棱长总和：L = 12a\n表面积：S表 = 6a²\n体积：V = a × a × a = a³",
                        example="棱长 4cm：\nL = 12×4 = 48cm\nS表 = 6×4² = 96cm²\nV = 4³ = 64cm³",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="圆柱（底面半径 r，高 h）",
                        formula="侧面积：S侧 = Ch = 2πrh = πdh\n表面积：S表 = S侧 + 2S底 = 2πrh + 2πr²\n体积：V = S底 × h = πr²h",
                        example="r = 3cm，h = 10cm：\nS侧 = 2×3.14×3×10 = 188.4cm²\nS表 = 188.4 + 2×28.26 = 244.92cm²\nV = 3.14×3²×10 = 282.6cm³",
                        grade="6年级",
                    ),
                    FormulaItem(
                        name="圆锥（底面半径 r，高 h）",
                        formula="体积：V = (1/3) × S底 × h = (1/3)πr²h\n等底等高关系：V柱 = 3V锥，V锥 = (1/3)V柱",
                        example="r = 3cm，h = 10cm：\nV = (1/3)×3.14×3²×10 = 94.2cm³",
                        grade="6年级",
                    ),
                ],
                tips=[
                    "生活实际问题看清“有几个面”：无盖鱼缸/水桶只算 1 个底面；通风管/烟囱/压路机滚筒只算侧面积。",
                    "计算圆锥体积千万别忘记乘 1/3！已知圆锥体积求高或底面积时，先把体积乘 3。",
                    "直柱体通用体积公式：长方体、正方体、圆柱的体积都可以写成 V = S底 × h。",
                ],
            ),
        ],
    ),
    Chapter(
        number="第六章",
        title="常用单位换算大全",
        subtitle="1—6年级贯穿始终，牢记进率与换算方向",
        sections=[
            Section(
                title="6.1 长度、面积、体积、质量、时间与人民币单位",
                items=[
                    FormulaItem(
                        name="长度单位",
                        formula="1 千米(km) = 1000 米(m)\n1 米 = 10 分米(dm) = 100 厘米(cm) = 1000 毫米(mm)\n1 分米 = 10 厘米；1 厘米 = 10 毫米",
                        example="2.5 千米 = 2500 米\n35 厘米 = 0.35 米",
                        grade="1—3年级",
                    ),
                    FormulaItem(
                        name="面积单位",
                        formula="1 平方千米(km²) = 100 公顷 = 1000000 平方米\n1 公顷 = 10000 平方米(m²)\n1 平方米 = 100 平方分米(dm²)\n1 平方分米 = 100 平方厘米(cm²)",
                        example="3 公顷 = 30000 平方米\n450 平方分米 = 4.5 平方米",
                        grade="3—4年级",
                    ),
                    FormulaItem(
                        name="体积与容积单位",
                        formula="1 立方米(m³) = 1000 立方分米(dm³)\n1 立方分米 = 1000 立方厘米(cm³)\n1 升(L) = 1000 毫升(mL)\n1 升 = 1 立方分米；1 毫升 = 1 立方厘米",
                        example="2.4 升 = 2400 毫升 = 2400 立方厘米\n0.5 立方米 = 500 立方分米",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="质量（重量）单位",
                        formula="1 吨(t) = 1000 千克(kg)\n1 千克 = 1000 克(g)",
                        example="1.8 吨 = 1800 千克；750 克 = 0.75 千克",
                        grade="2—3年级",
                    ),
                    FormulaItem(
                        name="时间单位与闰年判断",
                        formula="1 世纪 = 100 年；1 年 = 12 个月\n平年 365 天（2月28天）；闰年 366 天（2月29天）\n大月(31天)：1、3、5、7、8、10、12月\n小月(30天)：4、6、9、11月\n1 日 = 24 时；1 时 = 60 分；1 分 = 60 秒",
                        example="闰年判断：普通年份能被 4 整除（如 2024 年）；\n整百年份须能被 400 整除（2000 年是闰年，1900 年是平年）\n1.5 时 = 90 分（不是 150 分！）",
                        grade="1—3年级",
                    ),
                    FormulaItem(
                        name="人民币单位",
                        formula="1 元 = 10 角；1 角 = 10 分；1 元 = 100 分",
                        example="3 元 5 角 = 3.5 元 = 35 角",
                        grade="1年级",
                    ),
                ],
                tips=[
                    "换算总口诀：大单位化小单位 × 进率；小单位化大单位 ÷ 进率。",
                    "【高频易错】面积单位中，1 公顷 = 10000 平方米（进率是 10000，不是 100！）；时间单位是 60 进制，2.25 时 = 2 时 15 分，不是 2 时 25 分。",
                ],
            ),
        ],
    ),
    Chapter(
        number="第七章",
        title="常见数量关系与经典应用题公式",
        subtitle="3—6年级解决问题核心模型，画图理解更高效",
        sections=[
            Section(
                title="7.1 基础数量关系",
                items=[
                    FormulaItem(
                        name="买卖问题",
                        formula="单价 × 数量 = 总价\n数量 = 总价 ÷ 单价；单价 = 总价 ÷ 数量",
                        example="每支笔 4 元，买 6 支：总价 = 4 × 6 = 24 元",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="行程基础",
                        formula="速度 × 时间 = 路程\n时间 = 路程 ÷ 速度；速度 = 路程 ÷ 时间",
                        example="汽车每小时行 60 千米，行 3 小时：路程 = 60 × 3 = 180 千米",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="工程问题",
                        formula="工作效率 × 工作时间 = 工作总量\n合作时间 = 工作总量 ÷ 效率和",
                        example="甲单独做需 6 天，乙需 3 天，合作需：\n1 ÷ (1/6 + 1/3) = 1 ÷ 1/2 = 2 天",
                        grade="6年级",
                    ),
                ],
            ),
            Section(
                title="7.2 行程专题（相遇、追及、流水、过桥）",
                items=[
                    FormulaItem(
                        name="相遇问题（相向而行）",
                        formula="总路程 = 速度和 × 相遇时间\n相遇时间 = 总路程 ÷ 速度和",
                        example="甲 60km/h，乙 40km/h，相距 300km 同时相向出发：\n相遇时间 = 300 ÷ (60 + 40) = 3 小时",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="追及问题（同向而行）",
                        formula="追及路程 = 速度差 × 追及时间\n追及时间 = 追及路程 ÷ 速度差",
                        example="甲 80m/分，乙 60m/分，甲落后乙 100m：\n追及时间 = 100 ÷ (80 − 60) = 5 分钟",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="流水行船问题",
                        formula="顺水速度 = 船速 + 水速；逆水速度 = 船速 − 水速\n船速 = (顺水速度 + 逆水速度) ÷ 2\n水速 = (顺水速度 − 逆水速度) ÷ 2",
                        example="顺水 18km/h，逆水 12km/h：\n船速 = (18+12)÷2 = 15km/h\n水速 = (18−12)÷2 = 3km/h",
                        grade="5—6年级",
                    ),
                    FormulaItem(
                        name="火车过桥 / 隧道",
                        formula="总路程 = 桥长 + 车长\n过桥时间 = (桥长 + 车长) ÷ 车速",
                        example="车长 100m，桥长 500m，车速 20m/s：\n过桥时间 = (500 + 100) ÷ 20 = 30 秒",
                        grade="5—6年级",
                    ),
                ],
            ),
            Section(
                title="7.3 和差倍、植树、盈亏、鸡兔同笼与统计",
                items=[
                    FormulaItem(
                        name="和差问题",
                        formula="大数 = (和 + 差) ÷ 2\n小数 = (和 − 差) ÷ 2",
                        example="两数和为 50，差为 10：\n大数 = (50+10)÷2 = 30，小数 = (50−10)÷2 = 20",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="和倍问题",
                        formula="小数（1倍数）= 和 ÷ (倍数 + 1)\n大数 = 小数 × 倍数（或 和 − 小数）",
                        example="两数和 48，大数是小数 3 倍：\n小数 = 48÷(3+1) = 12，大数 = 12×3 = 36",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="差倍问题",
                        formula="小数（1倍数）= 差 ÷ (倍数 − 1)\n大数 = 小数 × 倍数（或 小数 + 差）",
                        example="两数差 24，大数是小数 4 倍：\n小数 = 24÷(4−1) = 8，大数 = 8×4 = 32",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="植树问题（间隔数 = 总长 ÷ 间距）",
                        formula="1. 两端都栽：棵数 = 间隔数 + 1\n2. 只栽一端 / 封闭图形：棵数 = 间隔数\n3. 两端都不栽：棵数 = 间隔数 − 1",
                        example="100m 路每隔 5m 栽树，间隔数 = 100÷5 = 20：\n两端都栽 21 棵；圆形花坛 20 棵；两端不栽 19 棵",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="盈亏问题",
                        formula="一盈一亏：份数 = (盈 + 亏) ÷ 两次分配差\n双盈：份数 = (大盈 − 小盈) ÷ 两次分配差\n双亏：份数 = (大亏 − 小亏) ÷ 两次分配差",
                        example="分苹果，每人 4 个余 5 个，每人 5 个少 3 个：\n人数 = (5+3)÷(5−4) = 8 人\n苹果 = 4×8+5 = 37 个",
                        grade="5年级",
                    ),
                    FormulaItem(
                        name="鸡兔同笼（假设法）",
                        formula="假设全是鸡：兔数 = (总脚数 − 2×总头数) ÷ (4 − 2)\n假设全是兔：鸡数 = (4×总头数 − 总脚数) ÷ (4 − 2)",
                        example="10 个头，28 只脚：\n兔 = (28 − 2×10)÷2 = 4 只，鸡 = 10 − 4 = 6 只\n验算：4×4 + 6×2 = 28 只脚",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="平均数",
                        formula="平均数 = 总数量 ÷ 总份数",
                        example="3 次测验 90、94、98 分：\n平均分 = (90+94+98) ÷ 3 = 94 分",
                        grade="4年级",
                    ),
                    FormulaItem(
                        name="等差数列求和（高年级拓展）",
                        formula="项数 = (末项 − 首项) ÷ 公差 + 1\n和 = (首项 + 末项) × 项数 ÷ 2",
                        example="1 + 2 + 3 + … + 100：\n和 = (1 + 100) × 100 ÷ 2 = 5050",
                        grade="5—6年级",
                    ),
                    FormulaItem(
                        name="鸽巢原理（抽屉原理）",
                        formula="m 个物体放进 n 个抽屉（m > n）：\n若 m ÷ n = q …… r（r > 0），至少有一个抽屉放 q + 1 个\n若整除（r = 0），至少有一个抽屉放 q 个",
                        example="7 本书放进 3 个抽屉：7 ÷ 3 = 2 …… 1\n至少有一个抽屉里放进 2 + 1 = 3 本书",
                        grade="6年级",
                    ),
                ],
                tips=[
                    "【高频易错】往返平均速度 ≠ 两次速度的平均值！必须是“总路程 ÷ 总时间”。例如单程 120km，去时 60km/h（用 2h），回时 40km/h（用 3h），平均速度 = (120+120)÷(2+3) = 48km/h，而不是 (60+40)÷2 = 50km/h。",
                ],
            ),
        ],
    ),
]

# 第八章：常用计算速记表（独立排版为紧凑速查表，方便打印贴墙）
PI_MULTIPLES: List[Tuple[int, str]] = [
    (1, "3.14"),
    (2, "6.28"),
    (3, "9.42"),
    (4, "12.56"),
    (5, "15.70"),
    (6, "18.84"),
    (7, "21.98"),
    (8, "25.12"),
    (9, "28.26"),
    (10, "31.40"),
    (12, "37.68"),
    (15, "47.10"),
    (16, "50.24"),
    (25, "78.50"),
    (36, "113.04"),
    (49, "153.86"),
    (64, "200.96"),
    (81, "254.34"),
]

SQUARES_TABLE: List[Tuple[int, int]] = [(n, n * n) for n in range(1, 21)]
CUBES_TABLE: List[Tuple[int, int]] = [(n, n * n * n) for n in range(1, 11)]

FRACTION_DECIMAL_PERCENT: List[Tuple[str, str, str]] = [
    ("1/2", "0.5", "50%"),
    ("1/4", "0.25", "25%"),
    ("3/4", "0.75", "75%"),
    ("1/5", "0.2", "20%"),
    ("2/5", "0.4", "40%"),
    ("3/5", "0.6", "60%"),
    ("4/5", "0.8", "80%"),
    ("1/8", "0.125", "12.5%"),
    ("3/8", "0.375", "37.5%"),
    ("5/8", "0.625", "62.5%"),
    ("7/8", "0.875", "87.5%"),
    ("1/10", "0.1", "10%"),
    ("1/20", "0.05", "5%"),
    ("1/25", "0.04", "4%"),
    ("1/50", "0.02", "2%"),
    ("1/100", "0.01", "1%"),
]
