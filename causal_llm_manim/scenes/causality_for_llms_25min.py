from manim import *
import numpy as np

# =============================================================
# Causality for Large Language Models - NeurIPS 2024 Tutorial
# Manim source for a 50-60 minute explanatory video, 3Blue1Brown-inspired
# Target: manim==0.20.1
# Render each scene separately, then concatenate.
# =============================================================

config.frame_width = 16
config.frame_height = 9
config.pixel_width = 1920
config.pixel_height = 1080

BG = "#0b1020"
BLUE = "#4EA3FF"
ORANGE = "#FFB347"
YELLOW = "#FFD166"
GREEN = "#6EE7B7"
RED = "#FF5C7A"
PURPLE = "#A78BFA"
GRAY = "#9CA3AF"
WHITE2 = "#F8FAFC"
SAFE_TEXT_WIDTH = 13.4
WAIT_SCALE = 2.25


def t(text, size=36, color=WHITE2, weight=NORMAL, **kwargs):
    """Text helper with font fallback."""
    max_width = kwargs.pop("max_width", None)
    line_spacing = kwargs.pop("line_spacing", 0.16)
    max_width = max_width or SAFE_TEXT_WIDTH
    lines = str(text).split("\n")
    if len(lines) > 1:
        txt = VGroup(*[
            Text(line if line else " ", font="Segoe UI", font_size=size, color=color, weight=weight, **kwargs)
            for line in lines
        ]).arrange(DOWN, buff=line_spacing)
    else:
        txt = Text(text, font="Segoe UI", font_size=size, color=color, weight=weight, **kwargs)
    if max_width and txt.width > max_width:
        txt.scale_to_fit_width(max_width)
    return txt


def title(text, subtitle=None):
    main = t(text, 54, YELLOW, BOLD, max_width=SAFE_TEXT_WIDTH)
    if subtitle:
        sub = t(subtitle, 28, GRAY, max_width=SAFE_TEXT_WIDTH)
        return VGroup(main, sub).arrange(DOWN, buff=0.28)
    return main


def node(label, color=BLUE, radius=0.55, text_size=26):
    circ = Circle(radius=radius, color=color, fill_opacity=0.22, stroke_width=4)
    lab = t(label, text_size, WHITE2, BOLD).move_to(circ.get_center())
    if lab.width > radius * 1.55:
        lab.scale_to_fit_width(radius * 1.55)
    if lab.height > radius * 1.35:
        lab.scale_to_fit_height(radius * 1.35)
    return VGroup(circ, lab)


def causal_arrow(a, b, color=WHITE2, buff=0.1, stroke_width=5):
    direction = b.get_center() - a.get_center()
    if np.linalg.norm(direction) == 0:
        direction = RIGHT
    start = a.get_boundary_point(direction)
    end = b.get_boundary_point(-direction)
    return Arrow(start, end, buff=buff, color=color, stroke_width=stroke_width, max_tip_length_to_length_ratio=0.12)


def label_box(text, color=BLUE, width=None, size=28):
    text_width = (width - 0.65) if width else SAFE_TEXT_WIDTH
    txt = t(text, size, WHITE2, max_width=max(text_width, 0.8))
    box_width = width if width else min(txt.width + 0.55, SAFE_TEXT_WIDTH + 0.55)
    box = RoundedRectangle(corner_radius=0.18, height=txt.height + 0.46, width=box_width,
                           color=color, fill_color=color, fill_opacity=0.18, stroke_width=3)
    return VGroup(box, txt)


def bullet_list(items, size=29, color=WHITE2, dot_color=YELLOW, max_width=12.0):
    group = VGroup()
    for item in items:
        dot = Dot(radius=0.07, color=dot_color)
        txt = t(item, size, color, max_width=max_width - 0.45)
        row = VGroup(dot, txt).arrange(RIGHT, buff=0.25)
        group.add(row)
    group.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    if group.width > max_width:
        group.scale_to_fit_width(max_width)
    return group


def small_caption(text, max_width=4.0):
    return t(text, 18, GRAY, max_width=max_width)


class BaseScene(Scene):
    def setup(self):
        self.camera.background_color = BG

    def wait(self, duration=DEFAULT_WAIT_TIME, stop_condition=None, frozen_frame=None):
        return super().wait(duration * WAIT_SCALE, stop_condition=stop_condition, frozen_frame=frozen_frame)

    def section(self, text, subtitle=None, wait=1.0):
        card = title(text, subtitle)
        self.play(FadeIn(card, shift=UP * 0.2), run_time=1.0)
        self.wait(wait)
        self.play(FadeOut(card, shift=UP * 0.2), run_time=0.7)

    def source_tag(self, text="NeurIPS 2024 • Causality for LLMs"):
        tag = small_caption(text, max_width=3.6).to_corner(DR, buff=0.18).set_opacity(0.38)
        self.add(tag)
        return tag


# -------------------------------------------------------------
# Scene 1: Why causality for LLMs?
# -------------------------------------------------------------
class Act01_Intro_Reliability(BaseScene):
    def construct(self):
        self.section("Causality for Large Language Models", "Từ tương quan đến hành động đáng tin cậy", wait=1.3)
        self.source_tag()

        # Chat style hallucination example
        prompt_box = RoundedRectangle(corner_radius=0.25, width=11.8, height=1.15, color=BLUE, fill_opacity=0.08)
        prompt_text = t("User: Làm thế nào để phô mai dính chặt vào pizza?", 30)
        prompt = VGroup(prompt_box, prompt_text).to_edge(UP, buff=0.8)
        ans_box = RoundedRectangle(corner_radius=0.25, width=12.5, height=1.6, color=RED, fill_opacity=0.10)
        ans_text = t("AI: Trộn 1/8 cốc keo dán không độc vào nước sốt...", 30)
        ans = VGroup(ans_box, ans_text).next_to(prompt, DOWN, buff=0.7)
        warn = t("Plausible text ≠ reliable world model", 38, RED, BOLD).next_to(ans, DOWN, buff=0.8)
        self.play(FadeIn(prompt, shift=RIGHT), run_time=1.2)
        self.wait(3.4)
        self.play(FadeIn(ans, shift=RIGHT), run_time=1.2)
        self.play(Indicate(ans_text, color=RED), run_time=1.0)
        self.play(Write(warn), run_time=1.0)
        self.wait(27.0)
        self.play(FadeOut(prompt), FadeOut(ans), FadeOut(warn), run_time=0.8)

        # Three modes: direct, RAG, structured reasoning
        q = label_box("Question", YELLOW, size=30).shift(LEFT * 5.7)
        direct = label_box("v1: Direct generation\nDễ hallucination", RED, width=4.0, size=25).shift(RIGHT * 1.3 + UP * 2.1)
        rag = label_box("v2: LLM + RAG\nTìm nguồn, nhưng chọn nguồn nào?", ORANGE, width=5.2, size=25).shift(RIGHT * 1.3)
        formal = label_box("v3: Structured reasoning\nGraph + code + causal inference", GREEN, width=5.6, size=25).shift(RIGHT * 1.3 + DOWN * 2.1)
        arrows = VGroup(causal_arrow(q, direct, RED), causal_arrow(q, rag, ORANGE), causal_arrow(q, formal, GREEN))
        self.play(FadeIn(q), run_time=0.8)
        self.play(LaggedStart(Create(arrows[0]), FadeIn(direct), Create(arrows[1]), FadeIn(rag), Create(arrows[2]), FadeIn(formal), lag_ratio=0.25), run_time=3.5)
        self.wait(36.0)
        self.play(FadeOut(VGroup(q, direct, rag, formal, arrows)), run_time=0.8)

        # Correlation scatter: ice cream and shark attacks
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=8.5, y_length=5.2,
                    axis_config={"color": GRAY, "stroke_width": 3}).shift(DOWN * 0.2)
        xlab = t("Doanh số kem", 24, GRAY).next_to(axes.x_axis, DOWN)
        ylab = t("Vụ cá mập", 24, GRAY).rotate(PI/2).next_to(axes.y_axis, LEFT)
        rng = np.random.default_rng(4)
        xs = np.linspace(1, 9, 30)
        ys = xs * 0.85 + rng.normal(0, 0.7, len(xs)) + 0.8
        dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.06, color=BLUE) for x, y in zip(xs, ys)])
        reg = Line(axes.c2p(1, 1.5), axes.c2p(9, 8.2), color=YELLOW, stroke_width=5)
        corr = t("Tương quan mạnh", 38, YELLOW, BOLD).to_edge(UP, buff=0.7)
        self.play(Create(axes), FadeIn(xlab), FadeIn(ylab), Write(corr), run_time=1.4)
        self.play(LaggedStartMap(FadeIn, dots, lag_ratio=0.035), Create(reg), run_time=2.4)
        bad_arrow = Arrow(LEFT * 1.6 + DOWN * 2.9, RIGHT * 2.6 + DOWN * 2.9, color=RED, stroke_width=7)
        bad = t("Kem → Cá mập?", 38, RED, BOLD).next_to(bad_arrow, DOWN)
        self.play(Create(bad_arrow), Write(bad), run_time=1.0)
        self.wait(29.2)
        self.play(FadeOut(VGroup(axes, xlab, ylab, dots, reg, corr, bad_arrow, bad)), run_time=0.8)

        # Confounder graph explanation
        summer = node("Mùa hè", YELLOW, 0.75, 28).move_to(UP * 2.1)
        ice = node("Kem", BLUE, 0.7, 28).move_to(LEFT * 3.2 + DOWN * 0.6)
        shark = node("Cá mập", RED, 0.7, 28).move_to(RIGHT * 3.2 + DOWN * 0.6)
        a1, a2 = causal_arrow(summer, ice, YELLOW), causal_arrow(summer, shark, YELLOW)
        false = DashedLine(ice.get_right(), shark.get_left(), color=RED, stroke_width=5)
        txt1 = t("Biến ẩn / confounder", 34, YELLOW, BOLD).next_to(summer, UP, buff=0.4)
        txt2 = t("Tương quan giữa hai biến không chứng minh nhân quả", 30, WHITE2).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(summer), FadeIn(ice), FadeIn(shark), run_time=1.0)
        self.play(Create(a1), Create(a2), Write(txt1), run_time=1.5)
        self.play(Create(false), Write(txt2), run_time=1.0)
        self.wait(38.2)
        self.play(FadeOut(VGroup(summer, ice, shark, a1, a2, false, txt1, txt2)), run_time=0.8)

        bridge = Line(LEFT * 5.5, RIGHT * 5.5, color=GRAY, stroke_width=8).shift(DOWN * 0.6)
        data = label_box("DATA\nquá khứ", BLUE, width=2.6).shift(LEFT * 4.7 + UP * 0.4)
        action = label_box("ACTION\ntương lai", GREEN, width=2.9).shift(RIGHT * 4.7 + UP * 0.4)
        cause = t("CAUSALITY", 58, YELLOW, BOLD).move_to(UP * 0.3)
        qmark = t("Nếu ta can thiệp, kết quả có đổi không?", 34, WHITE2).to_edge(DOWN, buff=0.9)
        self.play(Create(bridge), FadeIn(data), FadeIn(action), run_time=1.0)
        self.play(Write(cause), Write(qmark), run_time=1.5)
        self.wait(40.5)
        self.play(FadeOut(VGroup(bridge, data, action, cause, qmark)), run_time=0.8)


# -------------------------------------------------------------
# Scene 2: Causal graphs and basic structures
# -------------------------------------------------------------
class Act02_Causal_Graphs(BaseScene):
    def construct(self):
        self.section("Ngôn ngữ của nhân quả", "Causal Graphs, ICM, independence", wait=1.0)
        self.source_tag()

        # Graph basics
        x = node("X", BLUE).shift(LEFT * 2.2)
        y = node("Y", ORANGE).shift(RIGHT * 2.2)
        arr = causal_arrow(x, y, YELLOW)
        top = t("Causal graph G = (V, E)", 44, YELLOW, BOLD).to_edge(UP, buff=0.7)
        expl = bullet_list([
            "Node = biến ngẫu nhiên / causal variable",
            "Mũi tên X → Y = X là nguyên nhân trực tiếp của Y",
            "X là parent, Y là child",
        ], size=30).to_edge(DOWN, buff=0.8)
        self.play(Write(top), FadeIn(x), FadeIn(y), Create(arr), run_time=1.6)
        self.play(FadeIn(expl, shift=UP), run_time=1.2)
        self.wait(40.5)
        self.play(FadeOut(VGroup(top, x, y, arr, expl)), run_time=0.8)

        # ICM factorization
        z = node("Z", RED).move_to(LEFT * 3.0 + UP * 2.1)
        x = node("X", BLUE).move_to(LEFT * 5.0 + UP * 0.2)
        y = node("Y", ORANGE).move_to(LEFT * 1.0 + UP * 0.2)
        w = node("W", GREEN).move_to(LEFT * 3.0 + DOWN * 2.0)
        edges = VGroup(causal_arrow(z, x), causal_arrow(z, y), causal_arrow(x, w), causal_arrow(y, w))
        formula = t("P(X\u2081,...,X\u2099) = \u220f\u1d62 P(X\u1d62 | PA\u1d62)", 28, WHITE2, max_width=5.1).to_edge(RIGHT, buff=0.8).shift(UP * 0.8)
        icm = t("Independent Causal Mechanisms", 35, YELLOW, BOLD).to_edge(UP, buff=0.7)
        note = t("Mỗi cơ chế địa phương có thể được thay đổi độc lập", 26, GRAY, max_width=5.1).next_to(formula, DOWN, buff=0.5)
        self.play(Write(icm), FadeIn(VGroup(z, x, y, w)), Create(edges), run_time=1.6)
        self.play(Write(formula), FadeIn(note), run_time=1.2)
        self.wait(49.5)
        self.play(FadeOut(VGroup(z, x, y, w, edges, formula, icm, note)), run_time=0.8)

        # Plant example
        loc = node("Location", RED, 0.76, 22).move_to(LEFT * 2.4 + UP * 2.2)
        rain = node("Rain", BLUE, 0.68, 24).move_to(LEFT * 5.1 + UP * 0.3)
        sun = node("Sun", ORANGE, 0.68, 24).move_to(LEFT * 0.1 + UP * 0.3)
        grow = node("Plant\ngrowth", GREEN, 0.84, 20).move_to(LEFT * 2.4 + DOWN * 2.1)
        edges = VGroup(causal_arrow(loc, rain), causal_arrow(loc, sun), causal_arrow(rain, grow), causal_arrow(sun, grow))
        f1 = t("P(Loc, Rain, Sun, Grow)", 26, WHITE2, max_width=5.3).shift(RIGHT * 3.5 + UP * 1.4)
        f2 = t("= P(Loc)\u00b7P(Rain|Loc)\u00b7P(Sun|Loc)\u00b7P(Grow|Rain,Sun)", 19, WHITE2, max_width=5.3).next_to(f1, DOWN, aligned_edge=LEFT)
        self.play(FadeIn(VGroup(loc, rain, sun, grow)), Create(edges), run_time=1.6)
        self.play(Write(f1), Write(f2), run_time=1.4)
        self.wait(40.5)
        self.play(FadeOut(VGroup(loc, rain, sun, grow, edges, f1, f2)), run_time=0.8)

        # Three basic structures
        heading = t("Ba cấu trúc đồ thị cơ bản", 44, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(heading), run_time=0.7)

        def small_graph(kind, center):
            A = node("A", RED, 0.38, 20).move_to(center + UP * 0.8)
            B = node("B", BLUE, 0.38, 20).move_to(center + LEFT * 1.05 + DOWN * 0.55)
            C = node("C", ORANGE, 0.38, 20).move_to(center + RIGHT * 1.05 + DOWN * 0.55)
            if kind == "chain":
                A.move_to(center + LEFT * 1.3); B.move_to(center); C.move_to(center + RIGHT * 1.3)
                ar = VGroup(causal_arrow(A, B, stroke_width=4), causal_arrow(B, C, stroke_width=4))
                cap = t("Chain: A → B → C\nB là mediator", 24, WHITE2).next_to(B, DOWN, buff=0.8)
            elif kind == "fork":
                ar = VGroup(causal_arrow(A, B, stroke_width=4), causal_arrow(A, C, stroke_width=4))
                cap = t("Fork: B ← A → C\nA là confounder", 24, WHITE2).next_to(C, DOWN, buff=0.8).shift(LEFT * 1.1)
            else:
                ar = VGroup(causal_arrow(B, A, stroke_width=4), causal_arrow(C, A, stroke_width=4))
                cap = t("Collider: B → A ← C\nConditioning tạo phụ thuộc", 24, WHITE2).next_to(A, DOWN, buff=1.4)
            return VGroup(A, B, C, ar, cap)

        g1 = small_graph("chain", LEFT * 4.8)
        g2 = small_graph("fork", ORIGIN)
        g3 = small_graph("collider", RIGHT * 4.8)
        self.play(LaggedStart(FadeIn(g1), FadeIn(g2), FadeIn(g3), lag_ratio=0.4), run_time=2.2)
        self.wait(51.8)
        self.play(FadeOut(VGroup(heading, g1, g2, g3)), run_time=0.8)

        # Collider example
        gas = node("Hết\nxăng", BLUE, 0.72, 21).move_to(LEFT * 3.3 + UP * 1.0)
        bat = node("Ắc-quy\nhỏng", ORANGE, 0.72, 21).move_to(RIGHT * 3.3 + UP * 1.0)
        car = node("Xe không\nnổ máy", RED, 0.95, 21).move_to(DOWN * 1.2)
        arrows = VGroup(causal_arrow(gas, car), causal_arrow(bat, car))
        indep = t("Gas \u22a5 Battery", 38, GREEN).to_edge(UP, buff=0.8)
        dep = t("Gas NOT\u22a5 Battery | Car fails", 32, RED).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(VGroup(gas, bat, car)), Create(arrows), Write(indep), run_time=1.4)
        self.wait(18.0)
        self.play(Indicate(car, color=RED), ReplacementTransform(indep.copy(), dep), run_time=1.5)
        link = DashedLine(gas.get_right(), bat.get_left(), color=RED, stroke_width=4)
        self.play(Create(link), run_time=0.8)
        self.wait(45.0)
        self.play(FadeOut(VGroup(gas, bat, car, arrows, indep, dep, link)), run_time=0.8)


# -------------------------------------------------------------
# Scene 3: Intervention and Simpson's paradox
# -------------------------------------------------------------
class Act03_Intervention_Simpson(BaseScene):
    def construct(self):
        self.section("Can thiệp: nhìn khác với làm", "P(Y|X) không giống P(Y|do(X))", wait=1.0)
        self.source_tag()

        # Ladder of causation
        levels = VGroup()
        names = [("Association", "P(Y | X)", BLUE), ("Intervention", "P(Y | do(X))", YELLOW), ("Counterfactual", "What if?", PURPLE)]
        for i, (name, formula, col) in enumerate(names):
            rect = RoundedRectangle(corner_radius=0.25, width=5.2, height=1.25, color=col, fill_opacity=0.16, stroke_width=4)
            lab = t(name, 30, WHITE2, BOLD)
            form = t(formula, 26, col)
            content = VGroup(lab, form).arrange(DOWN, buff=0.05).move_to(rect)
            box = VGroup(rect, content)
            box.move_to(DOWN * (1.8 - i * 1.8))
            levels.add(box)
        ladder_title = t("Pearl's Ladder of Causation", 44, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(ladder_title), run_time=0.8)
        self.play(LaggedStartMap(FadeIn, levels, shift=UP, lag_ratio=0.35), run_time=2.0)
        self.wait(45.0)
        self.play(FadeOut(VGroup(levels, ladder_title)), run_time=0.8)

        # Graph surgery
        z = node("Z", RED).move_to(UP * 2.1)
        x = node("X", BLUE).move_to(LEFT * 2.5 + DOWN * 0.1)
        y = node("Y", ORANGE).move_to(RIGHT * 2.5 + DOWN * 0.1)
        arrows = VGroup(causal_arrow(z, x), causal_arrow(z, y), causal_arrow(x, y, YELLOW))
        obs = t("Quan sát: P(Y | X)", 34, BLUE).to_edge(UP, buff=0.7)
        self.play(FadeIn(VGroup(z, x, y)), Create(arrows), Write(obs), run_time=1.5)
        self.wait(18.0)
        do_txt = t("Can thiệp: do(X = x)", 38, YELLOW, BOLD).to_edge(UP, buff=0.7)
        cut1 = Cross(arrows[0], stroke_color=RED, stroke_width=8)
        self.play(ReplacementTransform(obs, do_txt), Create(cut1), x[0].animate.set_fill(YELLOW, opacity=0.35), run_time=1.2)
        surgery = t("Graph surgery: cắt mọi mũi tên đi vào X", 30, WHITE2).to_edge(DOWN, buff=0.9)
        self.play(Write(surgery), run_time=0.8)
        self.wait(45.0)
        self.play(FadeOut(VGroup(z, x, y, arrows, do_txt, cut1, surgery)), run_time=0.8)

        # Simpson kidney stone table
        heading = t("Simpson's Paradox: điều trị sỏi thận", 42, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(heading), run_time=0.8)
        table = MobjectTable(
            [[t("A: mổ mở", 24), t("78%", 24)], [t("B: nội soi", 24), t("83%", 24)]],
            col_labels=[t("Phương pháp", 24), t("Tổng thể", 24)],
            include_outer_lines=True,
            line_config={"stroke_width": 2, "color": GRAY},
        ).scale(0.75).shift(LEFT * 3.8)
        verdict = t("Nhìn tổng thể: B thắng?", 30, RED, BOLD).next_to(table, DOWN, buff=0.5)
        self.play(Create(table), Write(verdict), run_time=1.2)
        self.wait(18.0)

        detail = MobjectTable(
            [[t("A", 22), t("93%", 22), t("73%", 22)], [t("B", 22), t("87%", 22), t("69%", 22)]],
            col_labels=[t("PP", 22), t("Sỏi nhỏ", 22), t("Sỏi lớn", 22)],
            include_outer_lines=True,
            line_config={"stroke_width": 2, "color": GRAY},
        ).scale(0.7).shift(RIGHT * 3.2)
        verdict2 = t("Tách nhóm: A thắng cả hai!", 30, GREEN, BOLD).next_to(detail, DOWN, buff=0.5)
        self.play(Create(detail), Write(verdict2), run_time=1.2)
        self.wait(40.5)
        self.play(FadeOut(VGroup(table, detail, verdict, verdict2, heading)), run_time=0.8)

        # Confounder graph for Simpson
        stone = node("Kích thước\nsỏi", RED, 0.95, 21).move_to(UP * 2.2)
        treatment = node("Chọn\nđiều trị", BLUE, 0.92, 21).move_to(LEFT * 3.1 + DOWN * 0.4)
        success = node("Thành\ncông", GREEN, 0.92, 21).move_to(RIGHT * 3.1 + DOWN * 0.4)
        arrows = VGroup(causal_arrow(stone, treatment), causal_arrow(stone, success), causal_arrow(treatment, success, YELLOW))
        cap = t("Confounder làm aggregate statistic đánh lừa chúng ta", 34, RED, BOLD).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(VGroup(stone, treatment, success)), Create(arrows), Write(cap), run_time=1.5)
        self.wait(54.0)
        self.play(FadeOut(VGroup(stone, treatment, success, arrows, cap)), run_time=0.8)


# -------------------------------------------------------------
# Scene 4: Evaluating causal reasoning in LLMs
# -------------------------------------------------------------
class Act04_Evaluating_LLMs(BaseScene):
    def construct(self):
        self.section("LLM có suy luận nhân quả không?", "Knowledge-based vs Formal causal reasoning", wait=1.0)
        self.source_tag()

        # Two types of reasoning
        left = label_box("Knowledge-based reasoning\nVí dụ: hút thuốc → ung thư", GREEN, width=5.9, size=28).shift(LEFT * 3.8 + UP * 1.0)
        right = label_box("Formal causal reasoning\nGraph, do(), backdoor, collider", YELLOW, width=5.9, size=28).shift(RIGHT * 3.8 + UP * 1.0)
        brain = t("LLM", 48, BLUE, BOLD).move_to(DOWN * 1.7)
        a1 = Arrow(brain.get_top(), left.get_bottom(), buff=0.2, color=GREEN, stroke_width=5)
        a2 = Arrow(brain.get_top(), right.get_bottom(), buff=0.2, color=YELLOW, stroke_width=5)
        self.play(FadeIn(brain), FadeIn(left), FadeIn(right), Create(a1), Create(a2), run_time=1.5)
        self.wait(49.5)
        self.play(FadeOut(VGroup(left, right, brain, a1, a2)), run_time=0.8)

        # Corr2Cause example
        ice = node("Ice cream", BLUE).shift(LEFT * 3.2 + UP * 0.6)
        shark = node("Shark attack", ORANGE).shift(RIGHT * 3.2 + UP * 0.6)
        corr = DashedLine(ice.get_right(), shark.get_left(), color=GRAY, stroke_width=5)
        q = t("Can LLMs infer causation from correlation?", 38, YELLOW, BOLD).to_edge(UP, buff=0.6)
        options = bullet_list(["X causes Y", "Y causes X", "Common cause Z", "No causal claim from correlation alone"], size=29).to_edge(DOWN, buff=0.7)
        self.play(Write(q), FadeIn(VGroup(ice, shark)), Create(corr), FadeIn(options), run_time=1.6)
        self.wait(40.5)
        conf = node("Z: season", RED, 0.65, 22).move_to(UP * 2.2)
        arrs = VGroup(causal_arrow(conf, ice, RED), causal_arrow(conf, shark, RED))
        self.play(FadeIn(conf), Create(arrs), Indicate(options[2], color=RED), run_time=1.5)
        self.wait(27.0)
        self.play(FadeOut(VGroup(q, ice, shark, corr, options, conf, arrs)), run_time=0.8)

        # CLadder pipeline
        boxes = VGroup(
            label_box("1. Natural language story", BLUE, width=4.2, size=25),
            label_box("2. Causal graph", ORANGE, width=3.4, size=25),
            label_box("3. Query: association / intervention / counterfactual", PURPLE, width=5.8, size=25),
            label_box("4. Answer + explanation", GREEN, width=4.2, size=25),
        ).arrange(DOWN, buff=0.45).shift(LEFT * 3.2)
        arrs = VGroup(*[Arrow(boxes[i].get_bottom(), boxes[i+1].get_top(), buff=0.08, color=GRAY, stroke_width=4) for i in range(3)])
        title2 = t("CLadder-style evaluation", 42, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(title2), FadeIn(boxes[0]), run_time=0.8)
        for i in range(3):
            self.play(Create(arrs[i]), FadeIn(boxes[i+1]), run_time=0.6)
        bars_axes = Axes(x_range=[0, 4, 1], y_range=[0, 1, 0.25], x_length=5, y_length=3,
                         axis_config={"color": GRAY, "include_numbers": False}).shift(RIGHT * 3.8 + DOWN * 0.3)
        bars = VGroup()
        vals = [0.78, 0.60, 0.42]
        labels = ["Knowledge", "Graph", "Counterfactual"]
        for i, v in enumerate(vals):
            rect = Rectangle(width=0.65, height=3*v, color=[GREEN, YELLOW, RED][i], fill_opacity=0.55)
            rect.move_to(bars_axes.c2p(i+1, v/2))
            lab = t(labels[i], 18, WHITE2).next_to(rect, DOWN, buff=0.18)
            bars.add(VGroup(rect, lab))
        takeaway = t("Kết quả thường không đồng đều:\nnhớ kiến thức ≠ áp dụng luật causal", 27, WHITE2).next_to(bars_axes, DOWN, buff=0.5)
        self.play(Create(bars_axes), LaggedStartMap(FadeIn, bars, lag_ratio=0.25), FadeIn(takeaway), run_time=1.8)
        self.wait(60.8)
        self.play(FadeOut(VGroup(boxes, arrs, title2, bars_axes, bars, takeaway)), run_time=0.8)

        # Chain of Thought not enough
        prompt = label_box("CoT: Identify graph → find confounder → adjust", BLUE, width=9.8, size=27).to_edge(UP, buff=1.2)
        pitfall = VGroup(
            label_box("Surface language bias", RED, width=4.0, size=25),
            label_box("Wrong graph rule", RED, width=3.8, size=25),
            label_box("Calculation error", RED, width=3.8, size=25),
        ).arrange(RIGHT, buff=0.5).shift(DOWN * 0.7)
        warning = t("Một lời giải nghe hợp lý vẫn có thể sai về nhân quả", 36, RED, BOLD).to_edge(DOWN, buff=0.9)
        self.play(FadeIn(prompt), run_time=0.7)
        self.play(LaggedStartMap(FadeIn, pitfall, lag_ratio=0.3), Write(warning), run_time=1.6)
        self.wait(54.0)
        self.play(FadeOut(VGroup(prompt, pitfall, warning)), run_time=0.8)


# -------------------------------------------------------------
# Scene 5: Causally understanding LLMs: black-box and white-box
# -------------------------------------------------------------
class Act05_Causally_Understanding_LLMs(BaseScene):
    def construct(self):
        self.section("Dùng causality để hiểu LLM", "Black-box tests và white-box interventions", wait=1.0)
        self.source_tag()

        # Black box tests
        black = RoundedRectangle(corner_radius=0.35, width=4.0, height=2.4, color=GRAY, fill_color="#111827", fill_opacity=0.9)
        llm = t("LLM\nblack box", 42, WHITE2, BOLD).move_to(black)
        box = VGroup(black, llm)
        inp = label_box("Prompt intervention\nđổi câu hỏi có kiểm soát", BLUE, width=4.2, size=25).shift(LEFT * 5)
        out = label_box("Behavioral effect\nđầu ra thay đổi thế nào?", GREEN, width=4.4, size=25).shift(RIGHT * 5)
        ar1, ar2 = causal_arrow(inp, box, BLUE), causal_arrow(box, out, GREEN)
        head = t("Black-box causal behavioral tests", 40, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(head), FadeIn(inp), FadeIn(box), FadeIn(out), Create(ar1), Create(ar2), run_time=1.6)
        self.wait(49.5)
        self.play(FadeOut(VGroup(head, inp, box, out, ar1, ar2)), run_time=0.8)

        # Neural net as causal graph
        layers = VGroup()
        for i in range(5):
            col = VGroup(*[Dot(radius=0.08, color=BLUE if i < 4 else YELLOW).shift(UP * (j-2) * 0.55) for j in range(5)])
            col.shift(LEFT * 4 + RIGHT * i * 2)
            layers.add(col)
        edges = VGroup()
        for i in range(4):
            for a in layers[i]:
                for b in layers[i+1]:
                    if abs(a.get_y() - b.get_y()) < 0.9:
                        edges.add(Line(a.get_center(), b.get_center(), color=GRAY, stroke_width=1.2, stroke_opacity=0.45))
        labels = VGroup(t("tokens", 20, GRAY).next_to(layers[0], DOWN), t("layers", 20, GRAY).next_to(layers[2], DOWN), t("output", 20, GRAY).next_to(layers[-1], DOWN))
        ttl = t("Computational graph ≈ causal graph", 42, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(ttl), Create(edges), FadeIn(layers), FadeIn(labels), run_time=2.0)
        self.wait(40.5)
        self.play(FadeOut(VGroup(ttl, edges, layers, labels)), run_time=0.8)

        # Activation patching
        clean = label_box("Clean run\nactivation A_clean", GREEN, width=3.6, size=25).shift(LEFT * 4 + UP * 1.5)
        corrupt = label_box("Corrupt run\nactivation A_corrupt", RED, width=3.8, size=25).shift(LEFT * 4 + DOWN * 1.5)
        target = label_box("Patch vào layer/head\n→ output sửa lại?", YELLOW, width=4.4, size=25).shift(RIGHT * 3.2)
        patch_arrow = Arrow(clean.get_right(), target.get_left(), color=GREEN, stroke_width=6, path_arc=-0.4)
        corrupt_arrow = Arrow(corrupt.get_right(), target.get_left(), color=RED, stroke_width=4, path_arc=0.35)
        ttl = t("Activation patching = can thiệp vào bên trong mô hình", 38, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(ttl), FadeIn(clean), FadeIn(corrupt), FadeIn(target), run_time=1.0)
        self.play(Create(patch_arrow), Create(corrupt_arrow), run_time=1.2)
        effect = t("Nếu output được cứu → activation đó có vai trò nhân quả", 31, GREEN, BOLD).to_edge(DOWN, buff=0.8)
        self.play(Write(effect), run_time=0.8)
        self.wait(56.2)
        self.play(FadeOut(VGroup(clean, corrupt, target, patch_arrow, corrupt_arrow, ttl, effect)), run_time=0.8)

        # Paris vs London mechanism competition
        prompt = t('"Giả sử thủ đô của Pháp là London.\nHỏi: thủ đô của Pháp là gì?"', 34, WHITE2).to_edge(UP, buff=0.7)
        factual = label_box("Factual mechanism\nParis", BLUE, width=3.6, size=27).shift(LEFT * 4 + DOWN * 0.2)
        copying = label_box("Copy mechanism\nLondon", PURPLE, width=3.6, size=27).shift(LEFT * 4 + DOWN * 2.1)
        out = label_box("Output token", YELLOW, width=3.2, size=27).shift(RIGHT * 4 + DOWN * 1.1)
        a1 = Arrow(factual.get_right(), out.get_left(), color=BLUE, stroke_width=5)
        a2 = Arrow(copying.get_right(), out.get_left(), color=PURPLE, stroke_width=8)
        london = t("London", 44, PURPLE, BOLD).next_to(out, RIGHT, buff=0.35)
        self.play(Write(prompt), FadeIn(factual), FadeIn(copying), FadeIn(out), run_time=1.2)
        self.play(Create(a1), Create(a2), FadeIn(london), run_time=1.3)
        self.wait(51.8)
        self.play(FadeOut(VGroup(prompt, factual, copying, out, a1, a2, london)), run_time=0.8)

        # Sparse autoencoder
        dense = VGroup(*[Dot(radius=0.055, color=BLUE).move_to(LEFT*4 + UP*(i-5)*0.28) for i in range(11)])
        enc = Triangle(color=YELLOW, fill_opacity=0.15).scale(0.9).rotate(-PI/2).move_to(LEFT * 1.8)
        sparse = VGroup()
        for i in range(26):
            x = 1.1 + (i % 7) * 0.55
            y = -1.5 + (i // 7) * 0.7
            color = YELLOW if i in [3, 10, 18] else GRAY
            opacity = 1.0 if color == YELLOW else 0.25
            sparse.add(Dot(radius=0.06, color=color, fill_opacity=opacity).move_to(np.array([x, y, 0])))
        sae = t("Sparse Autoencoder", 36, YELLOW, BOLD).to_edge(UP, buff=0.6)
        concept = t("Đặc trưng thưa: bias, toxicity, factuality, copying...", 30, WHITE2).to_edge(DOWN, buff=0.8)
        self.play(Write(sae), FadeIn(dense), FadeIn(enc), FadeIn(sparse), Write(concept), run_time=1.8)
        self.wait(56.2)
        self.play(FadeOut(VGroup(dense, enc, sparse, sae, concept)), run_time=0.8)


# -------------------------------------------------------------
# Scene 6: Mediation, causal abstraction, conclusion
# -------------------------------------------------------------
class Act06_Mediation_Conclusion(BaseScene):
    def construct(self):
        self.section("Cơ chế nhân quả bên trong", "Mediation analysis, causal abstraction, future directions", wait=1.0)
        self.source_tag()

        # Mediation diagram
        x = node("Input\nX", BLUE, 0.78, 22).shift(LEFT * 4)
        m = node("Mediator\nM", PURPLE, 0.88, 21).shift(UP * 1.6)
        y = node("Output\nY", GREEN, 0.78, 22).shift(RIGHT * 4)
        direct = causal_arrow(x, y, YELLOW)
        indirect1 = causal_arrow(x, m, PURPLE)
        indirect2 = causal_arrow(m, y, PURPLE)
        formulas = VGroup(
            t("TCE: tổng hiệu ứng", 28, YELLOW),
            t("NDE: hiệu ứng trực tiếp", 28, BLUE),
            t("NIE: hiệu ứng gián tiếp qua mediator", 28, PURPLE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(DOWN, buff=0.75)
        ttl = t("Causal mediation analysis", 42, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(ttl), FadeIn(VGroup(x, m, y)), Create(direct), Create(indirect1), Create(indirect2), FadeIn(formulas), run_time=1.8)
        self.wait(56.2)
        self.play(FadeOut(VGroup(x, m, y, direct, indirect1, indirect2, formulas, ttl)), run_time=0.8)

        # Causal abstraction
        low = RoundedRectangle(corner_radius=0.25, width=11.5, height=2.0, color=BLUE, fill_opacity=0.08).shift(DOWN * 1.3)
        high = RoundedRectangle(corner_radius=0.25, width=8.8, height=1.65, color=YELLOW, fill_opacity=0.12).shift(UP * 1.5)
        low_nodes = VGroup(*[Dot(radius=0.075, color=BLUE).move_to(low.get_left() + RIGHT*(1+i*0.8) + UP*np.sin(i)*0.35) for i in range(12)])
        high_nodes = VGroup(node("Concept A", GREEN, 0.55, 18).move_to(LEFT*2.4+UP*1.5), node("Concept B", PURPLE, 0.55, 18).move_to(UP*1.5), node("Concept C", ORANGE, 0.55, 18).move_to(RIGHT*2.4+UP*1.5))
        arrows = VGroup(causal_arrow(high_nodes[0], high_nodes[1], stroke_width=4), causal_arrow(high_nodes[1], high_nodes[2], stroke_width=4))
        map_arrow = Arrow(low.get_top(), high.get_bottom(), color=YELLOW, stroke_width=6)
        ttl = t("Causal abstraction: từ neuron sang khái niệm", 40, YELLOW, BOLD).to_edge(UP, buff=0.5)
        self.play(Write(ttl), FadeIn(low), FadeIn(high), FadeIn(low_nodes), FadeIn(high_nodes), Create(arrows), Create(map_arrow), run_time=2.0)
        self.wait(54.0)
        self.play(FadeOut(VGroup(low, high, low_nodes, high_nodes, arrows, map_arrow, ttl)), run_time=0.8)

        # Synthesis: two uses
        left = label_box("Causality FOR LLMs\nLLM suy luận đúng hơn", GREEN, width=5.2, size=28).shift(LEFT * 3.8)
        right = label_box("Causality OF LLMs\nHiểu và can thiệp bên trong", YELLOW, width=5.6, size=28).shift(RIGHT * 3.8)
        plus = t("+", 70, WHITE2, BOLD)
        ttl = t("Hai vai trò của causality", 44, YELLOW, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(ttl), FadeIn(left), FadeIn(right), Write(plus), run_time=1.2)
        self.wait(47.2)
        self.play(FadeOut(VGroup(left, right, plus, ttl)), run_time=0.8)

        # Final bridge
        data = label_box("Data\npatterns", BLUE, width=2.8, size=28).shift(LEFT * 5)
        graph = label_box("Causal graph\ndo()\ncounterfactual", YELLOW, width=3.4, size=27)
        action = label_box("Reliable\naction", GREEN, width=3.0, size=28).shift(RIGHT * 5)
        arrows = VGroup(causal_arrow(data, graph, BLUE), causal_arrow(graph, action, GREEN))
        final = t("Từ dự đoán văn bản → hiểu cơ chế → hành động an toàn", 36, WHITE2, BOLD).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(data), FadeIn(graph), FadeIn(action), Create(arrows), Write(final), run_time=1.8)
        self.wait(63.0)
        self.play(FadeOut(VGroup(data, graph, action, arrows, final)), run_time=0.8)

        outro = title("Causality for LLMs", "The next frontier for reliable AI")
        meta = t("Tutorial: Causality for Large Language Models • NeurIPS 2024 • Zhijing Jin & Sergio Garrido", 25, GRAY).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(outro, shift=UP), FadeIn(meta), run_time=1.2)
        self.wait(27.0)
        self.play(FadeOut(outro), FadeOut(meta), run_time=1.0)
