#!/usr/bin/env python3
"""数学图形：用坐标变换手绘 SVG（函数曲线、区域、图形示意），写回 docs 的 ```svg 块。

用法：
    python tools/figures.py            # 全量重写 FIGURES 中登记的图
    python tools/figures.py derivative # 只处理路径里含该关键字的页面
"""
import math
import pathlib
import re
import sys

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, 'reconfigure'):
        _s.reconfigure(encoding='utf-8')

DOCS = pathlib.Path('docs')

ACC = 'var(--accent)'
TEA = 'var(--teal)'
MUT = 'var(--muted)'
AMB = 'var(--amber)'
TXT = 'var(--text)'
GRID = 'var(--border)'
STRONG = 'var(--border-strong)'


def n(v):
    s = '%.2f' % v
    s = s.rstrip('0').rstrip('.')
    return s if s else '0'


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def tw(s, size):
    w = 0.0
    for ch in s:
        w += size * 1.0 if ord(ch) > 0x2E80 else size * 0.56
    return w


class Fig:
    def __init__(self):
        self.items = []

    def add(self, bb, svg):
        self.items.append((bb, svg))

    def text(self, x, y, s, size=12, color=MUT, anchor='start', weight=None, italic=False):
        w = tw(s, size)
        if anchor == 'middle':
            x1, x2 = x - w / 2, x + w / 2
        elif anchor == 'end':
            x1, x2 = x - w, x
        else:
            x1, x2 = x, x + w
        extra = ''
        if weight:
            extra += ' font-weight="%s"' % weight
        if italic:
            extra += ' font-style="italic"'
        self.add((x1, y - size * 0.85, x2, y + size * 0.28),
                 '<text x="%s" y="%s" font-size="%s" fill="%s" stroke="none" text-anchor="%s"%s>%s</text>'
                 % (n(x), n(y), n(size), color, anchor, extra, esc(s)))

    def line(self, x1, y1, x2, y2, color=TXT, w=1.6, dash=None, cap='round'):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.add((min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)),
                 '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="%s"%s/>'
                 % (n(x1), n(y1), n(x2), n(y2), color, n(w), cap, d))

    def path(self, pts, color=TXT, w=1.8, dash=None, fill='none', close=False, opacity=None):
        if not pts:
            return
        d = 'M ' + ' L '.join('%s %s' % (n(x), n(y)) for x, y in pts) + (' Z' if close else '')
        da = ' stroke-dasharray="%s"' % dash if dash else ''
        op = ' opacity="%s"' % opacity if opacity else ''
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        self.add((min(xs), min(ys), max(xs), max(ys)),
                 '<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"%s%s/>'
                 % (d, fill, color, n(w), da, op))

    def dot(self, x, y, r=3.2, color=ACC, fill=None):
        self.add((x - r, y - r, x + r, y + r),
                 '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="none"/>' % (n(x), n(y), n(r), fill or color))

    def head(self, x, y, ang, color=ACC, size=8):
        a = math.radians(ang)
        p1 = (x - size * math.cos(a - 0.38), y - size * math.sin(a - 0.38))
        p2 = (x - size * math.cos(a + 0.38), y - size * math.sin(a + 0.38))
        self.add((min(x, p1[0], p2[0]), min(y, p1[1], p2[1]), max(x, p1[0], p2[0]), max(y, p1[1], p2[1])),
                 '<path d="M %s %s L %s %s L %s %s Z" fill="%s" stroke="none"/>'
                 % (n(x), n(y), n(p1[0]), n(p1[1]), n(p2[0]), n(p2[1]), color))

    def arrow(self, x1, y1, x2, y2, color=ACC, w=1.7, size=8, dash=None):
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        gap = size * 0.75
        ex, ey = x2 - gap * math.cos(math.radians(ang)), y2 - gap * math.sin(math.radians(ang))
        self.line(x1, y1, ex, ey, color, w, dash)
        self.head(x2, y2, ang, color, size)

    def box(self, x, y, w, h, label='', color=STRONG, fill='none', size=12, tcolor=TXT, sub=''):
        self.add((x, y, x + w, y + h),
                 '<rect x="%s" y="%s" width="%s" height="%s" rx="9" fill="%s" stroke="%s" stroke-width="1.5"/>'
                 % (n(x), n(y), n(w), n(h), fill, color))
        if sub:
            self.text(x + w / 2, y + h / 2 - 2, label, size, tcolor, 'middle', '600')
            self.text(x + w / 2, y + h / 2 + 14, sub, size - 2, MUT, 'middle')
        elif label:
            self.text(x + w / 2, y + h / 2 + size * 0.35, label, size, tcolor, 'middle', '600')

    def mark(self, x, y, s, size=11, color=ACC, anchor='start', dy=-6, dx=0):
        self.text(x + dx, y + dy, s, size, color, anchor)

    # ---------- 输出 ----------
    def wrap(self, pad=16):
        x1 = min(b[0] for b, _ in self.items)
        y1 = min(b[1] for b, _ in self.items)
        x2 = max(b[2] for b, _ in self.items)
        y2 = max(b[3] for b, _ in self.items)
        w = x2 - x1 + 2 * pad
        h = y2 - y1 + 2 * pad
        body = []
        for bb, s in self.items:
            body.append('<g transform="translate(%s,%s)">%s</g>' % (n(pad - x1), n(pad - y1), s))
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s" '
                'style="max-width:%spx">%s</svg>' % (n(w), n(h), n(w), n(h), n(min(w, 620)), '\n'.join(body)))


class Plot:
    """把数学坐标映射到 SVG 坐标。x0,y0 为绘图区左上角，w,h 为宽高。"""

    def __init__(self, fig, x0, y0, w, h, xr, yr):
        self.f, self.x0, self.y0, self.w, self.h = fig, x0, y0, w, h
        self.xr, self.yr = xr, yr

    def X(self, x):
        return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def Y(self, y):
        return self.y0 + self.h - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def P(self, x, y):
        return (self.X(x), self.Y(y))

    def axes(self, xlabel='', ylabel='', xlab_dx=0, ylab_dy=0, arrows=True, color=STRONG):
        f = self.f
        y0 = self.Y(0) if self.yr[0] <= 0 <= self.yr[1] else self.y0 + self.h
        x0 = self.X(0) if self.xr[0] <= 0 <= self.xr[1] else self.x0
        f.line(self.x0, y0, self.x0 + self.w, y0, color, 1.5)
        f.line(x0, self.y0 + self.h, x0, self.y0, color, 1.5)
        if arrows:
            f.head(self.x0 + self.w, y0, 0, color, 7)
            f.head(x0, self.y0, -90, color, 7)
        if xlabel:
            f.text(self.x0 + self.w - 2 + xlab_dx, y0 + 20, xlabel, 12, MUT, 'end')
        if ylabel:
            f.text(x0 + 9 + ylab_dy, self.y0 - 4, ylabel, 12, MUT)
        return y0, x0

    def curve(self, fn, x1=None, x2=None, color=ACC, w=2.2, steps=260, dash=None):
        x1 = self.xr[0] if x1 is None else x1
        x2 = self.xr[1] if x2 is None else x2
        pts, run = [], []
        for i in range(steps + 1):
            x = x1 + (x2 - x1) * i / steps
            try:
                y = fn(x)
            except (ZeroDivisionError, ValueError):
                y = None
            if y is None or y != y or y < self.yr[0] - 0.35 * (self.yr[1] - self.yr[0]) \
                    or y > self.yr[1] + 0.35 * (self.yr[1] - self.yr[0]):
                if len(run) > 1:
                    self.f.path(run, color, w, dash)
                run = []
                continue
            run.append(self.P(x, y))
        if len(run) > 1:
            self.f.path(run, color, w, dash)

    def arrow(self, x1, y1, x2, y2, color=ACC, w=1.8, size=8, dash=None):
        self.f.arrow(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), color, w, size, dash)

    def seg(self, x1, y1, x2, y2, color=ACC, w=1.8, dash=None):
        self.f.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), color, w, dash)

    def vline(self, x, color=MUT, dash='4 4', w=1.1, y1=None, y2=None):
        y1 = self.yr[0] if y1 is None else y1
        y2 = self.yr[1] if y2 is None else y2
        self.f.line(self.X(x), self.Y(y1), self.X(x), self.Y(y2), color, w, dash)

    def hline(self, y, color=MUT, dash='4 4', w=1.1, x1=None, x2=None):
        x1 = self.xr[0] if x1 is None else x1
        x2 = self.xr[1] if x2 is None else x2
        self.f.line(self.X(x1), self.Y(y), self.X(x2), self.Y(y), color, w, dash)

    def dot(self, x, y, r=3.4, color=ACC):
        p = self.P(x, y)
        self.f.dot(p[0], p[1], r, color)

    def label(self, x, y, s, size=11, color=ACC, anchor='start', dx=6, dy=-7):
        p = self.P(x, y)
        self.f.text(p[0] + dx, p[1] + dy, s, size, color, anchor)

    def band(self, x1, y1, x2, y2, color=ACC, opacity=0.08):
        p1 = self.P(x1, y1)
        p2 = self.P(x2, y2)
        self.f.add((min(p1[0], p2[0]), min(p1[1], p2[1]), max(p1[0], p2[0]), max(p1[1], p2[1])),
                   '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="%s" stroke="none"/>'
                   % (n(min(p1[0], p2[0])), n(min(p1[1], p2[1])), n(abs(p2[0] - p1[0])), n(abs(p2[1] - p1[1])),
                      color, opacity))


# ==================== 图 1：割线趋近切线 ====================
def d_secant():
    f = Fig()
    p = Plot(f, 56, 26, 496, 232, (-0.35, 2.75), (-0.5, 5.2))
    y0, _ = p.axes('x', 'y')
    p.curve(lambda x: x * x, -0.1, 2.6, ACC, 2.4)
    def chord(x, h):
        return 1 + (2 + h) * (x - 1)

    for h, name in ((1.5, 'h=1.5'), (0.9, 'h=0.9'), (0.4, 'h=0.4')):
        p.seg(0.55, chord(0.55, h), 2.5, chord(2.5, h), AMB, 1.5, '5 4')
        p.dot(1 + h, (1 + h) ** 2, 2.8, AMB)
        if h > 1:
            p.label(1 + h, (1 + h) ** 2, name, 10, AMB, 'end', -5, -7)
        else:
            p.label(1 + h, (1 + h) ** 2, name, 10, AMB, 'start', 7, -4)
    p.seg(0.55, 2 * 0.55 - 1, 2.45, 2 * 2.45 - 1, ACC, 2.2)
    p.dot(1, 1, 3.6, ACC)
    p.label(1, 1, '切点 (1, 1)', 11, ACC, 'start', 14, 22)
    f.text(300, 268, 'h 越小，割线越贴近切线；斜率趋于 2', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 2：ε-δ 语言 ====================
def d_epsilon():
    f = Fig()
    p = Plot(f, 62, 30, 470, 220, (0.35, 2.2), (0.95, 3.6))
    y0, x0 = p.axes('x', 'y')
    x0v = 1.2
    A = x0v * x0v / 2 + 1
    eps = 0.3
    delta = 0.2
    p.band(0.35, A - eps, 2.2, A + eps, AMB, 0.10)
    p.band(x0v - delta, 0.95, x0v + delta, 3.6, TEA, 0.10)
    p.hline(A, AMB, '5 4', 1.3)
    p.hline(A - eps, AMB, '3 3', 1.0)
    p.hline(A + eps, AMB, '3 3', 1.0)
    p.vline(x0v, STRONG, '3 3', 1.0)
    p.vline(x0v - delta, TEA, '3 3', 1.0)
    p.vline(x0v + delta, TEA, '3 3', 1.0)
    p.curve(lambda x: x * x / 2 + 1, 0.35, 2.2, ACC, 2.3)
    p.dot(x0v, A, 3.4, ACC)
    f.text(p.X(x0v + delta) + 5, p.Y(0.95), 'δ', 12, TEA, 'start', '600')
    f.text(p.X(x0v - delta) - 5, p.Y(0.95), 'δ', 12, TEA, 'end', '600')
    f.text(p.X(x0v + 0.5) + 12, p.Y(A + eps) + 4, '+ε', 12, AMB, 'start', '600')
    f.text(p.X(x0v + 0.5) + 12, p.Y(A - eps) + 16, '−ε', 12, AMB, 'start', '600')
    p.label(x0v, A, 'A=f(x₀)', 11, ACC, 'start', 8, 16)
    f.text(300, 278, '给定 ε 的水平带，总能找到一个 δ 竖带，使带内的曲线全部落在水平带里', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 3：黎曼和 ====================
def d_riemann():
    f = Fig()
    p = Plot(f, 56, 26, 500, 236, (-0.1, 2.2), (-0.4, 4.5))
    y0, _ = p.axes('x', 'y')
    nseg = 8
    for i in range(nseg):
        a = 2 * i / nseg
        b = 2 * (i + 1) / nseg
        hgt = a * a
        x1, y1 = p.P(a, 0)
        x2, y2 = p.P(b, hgt)
        f.add((x1, y2, x2, y1),
              '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="0.16" stroke="%s" stroke-width="1"/>'
              % (n(x1), n(y2), n(x2 - x1), n(y1 - y2), ACC, ACC))
    p.curve(lambda x: x * x, 0, 2.05, ACC, 2.4)
    f.text(300, 284, '把 [0,2] 分成 n 份，用矩形面积之和逼近曲线下的面积', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 4：p 级数收敛性 ====================
def d_series():
    f = Fig()
    p = Plot(f, 62, 26, 460, 214, (0, 21), (0, 4.3))
    y0, x0 = p.axes('n', '部分和')
    s1 = s2 = 0.0
    a, b = [], []
    for i in range(1, 21):
        s1 += 1.0 / i
        s2 += 1.0 / (i * i)
        a.append(p.P(i, s1))
        b.append(p.P(i, s2))
    f.path(a, AMB, 2.0)
    f.path(b, ACC, 2.0)
    for i, (pa, pb) in enumerate(zip(a, b)):
        if i % 3 == 2:
            f.dot(pa[0], pa[1], 2.6, AMB)
            f.dot(pb[0], pb[1], 2.6, ACC)
    p.hline(math.pi ** 2 / 6, TEA, '5 4', 1.4)
    f.text(p.X(20.6) - 2, p.Y(math.pi ** 2 / 6) - 7, 'π²/6 ≈ 1.645', 11, TEA, 'end', '600')
    f.text(p.X(12), p.Y(3.45), 'Σ1/n：发散（缓慢增长）', 11.5, AMB, 'middle', '600')
    f.text(p.X(11), p.Y(1.18), 'Σ1/n²：收敛', 11.5, ACC, 'middle', '600')
    f.text(300, 282, '同样趋于 0 的通项，累加后一个发散一个收敛：p 级数只在 p>1 收敛', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 5：等高线与梯度（拉格朗日） ====================
def d_gradient():
    pi = math.pi
    f = Fig()
    p = Plot(f, 62, 24, 408, 240, (-2.2, 2.75), (-1.75, 1.75))
    p.axes('x', 'y')
    levels = ((0.5, 'f=0.5', 126), (1.0, 'f=1', 196), (1.9, 'f=1.9', 250))
    for c, lab, deg in levels:
        a, b = math.sqrt(c), math.sqrt(c / 2)
        pts = [(a * math.cos(t), b * math.sin(t)) for t in [i * 2 * pi / 140 for i in range(141)]]
        accent = abs(c - 1.0) < 1e-9
        f.path([p.P(x, y) for x, y in pts], ACC if accent else MUT, 2.0 if accent else 1.3, None if accent else '5 4')
        ang = math.radians(deg)
        px, py = a * math.cos(ang), b * math.sin(ang)
        if abs(deg - 90) < 1:
            p.label(px, py, lab, 10.5, ACC if accent else MUT, 'middle', 0, -9)
        else:
            p.label(px, py, lab, 10.5, ACC if accent else MUT, 'end', -9, 4)
    circ = [(math.cos(t), math.sin(t)) for t in [i * 2 * pi / 160 for i in range(161)]]
    f.path([p.P(x, y) for x, y in circ], TEA, 2.2)
    f.text(p.X(0.35), p.Y(-1.42), '约束 g = 1', 11.5, TEA, 'start', '600')
    p.seg(1, -1.25, 1, 1.25, MUT, 1.2, '3 4')
    f.text(p.X(1) + 5, p.Y(1.25), '公切线', 10.5, MUT)
    p.dot(1, 0, 3.8, TXT)
    # 两个梯度：同方向、不同长度，体现 ∇f = λ∇g
    p.arrow(1, 0, 1.42, 0, TEA, 3.4, 9)
    f.line(p.X(1.46), p.Y(0), p.X(1.9), p.Y(0), ACC, 1.4, '4 3')
    f.head(p.X(1.98), p.Y(0), 0, ACC, 8)
    f.text(p.X(1.42) - 4, p.Y(0) - 10, '∇g', 11.5, TEA, 'middle', '600')
    f.text(p.X(1.98), p.Y(0) + 24, '∇f', 11.5, ACC, 'middle', '600')
    f.text(300, 292, '最优点处两梯度平行：∇f = λ∇g（方向相同，长度差一个 λ）', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 6：极坐标面积元 ====================
def d_polar():
    pi = math.pi
    f = Fig()
    p = Plot(f, 60, 22, 272, 272, (-1.95, 1.95), (-1.95, 1.95))
    p.axes('x', 'y')
    for r, dy in ((0.7, 0), (1.2, 0), (1.7, 0)):
        pts = [(r * math.cos(t), r * math.sin(t)) for t in [i * 2 * pi / 140 for i in range(141)]]
        f.path([p.P(x, y) for x, y in pts], GRID, 1.2)
    for deg in range(0, 180, 30):
        a = math.radians(deg)
        p.seg(0, 0, 1.9 * math.cos(a), 1.9 * math.sin(a), GRID, 1.1)
    p.label(0.7 * math.cos(math.radians(205)), 0.7 * math.sin(math.radians(205)), 'r=0.7', 9.5, MUT, 'end', -3, 3)
    p.label(1.2 * math.cos(math.radians(160)), 1.2 * math.sin(math.radians(160)), 'r=1.2', 9.5, MUT, 'end', -3, 0)
    p.label(1.7 * math.cos(math.radians(232)), 1.7 * math.sin(math.radians(232)), 'r=1.7', 9.5, MUT, 'end', -3, 3)
    r1, r2, t1, t2 = 0.95, 1.5, math.radians(32), math.radians(58)
    quad = [(r1 * math.cos(t1), r1 * math.sin(t1)), (r2 * math.cos(t1), r2 * math.sin(t1)),
            (r2 * math.cos(t2), r2 * math.sin(t2)), (r1 * math.cos(t2), r1 * math.sin(t2))]
    f.path([p.P(x, y) for x, y in quad], ACC, 1.8, fill=ACC, close=True, opacity=0.22)
    arc = [(1.75 * math.cos(t), 1.75 * math.sin(t)) for t in [t1 + (t2 - t1) * i / 30 for i in range(31)]]
    f.path([p.P(x, y) for x, y in arc], TEA, 1.5)
    am = math.radians((32 + 58) / 2)
    f.text(p.X(1.82 * math.cos(am)) + 6, p.Y(1.82 * math.sin(am)), 'dθ', 11, TEA, 'start', '600')
    rm = math.radians(58)
    f.text(p.X(1.22 * math.cos(rm)) + 2, p.Y(1.22 * math.sin(rm)) - 8, 'dr', 11, AMB, 'middle', '600')
    f.text(p.X(0.42), p.Y(0.42), 'r', 11, MUT, 'middle', italic=True)
    p.arrow(1.35, 0.62, 1.05, 0.72, ACC, 1.2, 6)
    f.text(p.X(1.4), p.Y(0.66), 'ΔA ≈ r·dr·dθ', 11.5, ACC, 'start', '600')
    f.text(p.X(0), p.Y(-1.9), '把平面切成「环 × 扇形」小块，面积元换成 r dr dθ', 11, MUT, 'middle')
    return f.wrap()


# ==================== 图 7：三大定理 ====================
def d_ftc():
    f = Fig()
    f.box(20, 66, 152, 74, '格林公式', STRONG, 'none', 13, ACC, '平面区域 ↔ 边界曲线')
    f.box(232, 66, 152, 74, '斯托克斯公式', STRONG, 'none', 13, ACC, '曲面 ↔ 边界曲线')
    f.box(444, 66, 152, 74, '高斯公式', STRONG, 'none', 13, ACC, '体积 ↔ 闭曲面')
    f.arrow(176, 104, 226, 104, MUT, 1.7, 8)
    f.arrow(388, 104, 438, 104, MUT, 1.7, 8)
    f.text(201, 96, '升一维', 10.5, MUT, 'middle')
    f.text(413, 96, '再升一维', 10.5, MUT, 'middle')
    f.text(20, 44, '同一件事：区域内部的「旋度 / 散度」总和，等于边界上的「环量 / 通量」', 12, TXT, 'start', '600')
    f.text(20, 168, '记忆口诀：边界上的积分 = 内部导数的积分；维数越高，边界越低一维', 11.5, MUT)
    return f.wrap()


# ==================== 图 8：傅里叶部分和 ====================
def d_fourier():
    f = Fig()

    def square(x):
        s = 1.0 if math.sin(x) >= 0 else -1.0
        return s

    def partial(x, K):
        s = 0.0
        for k in range(1, K + 1):
            s += math.sin((2 * k - 1) * x) / (2 * k - 1)
        return 4 / math.pi * s

    pi = math.pi
    p = Plot(f, 64, 26, 470, 218, (-1.15 * pi, 1.15 * pi), (-1.7, 1.7))
    p.axes('x', 'y')
    p.curve(square, -1.1 * pi, 1.1 * pi, MUT, 1.4, dash='6 4')
    p.curve(lambda x: partial(x, 1), -1.1 * pi, 1.1 * pi, TEA, 1.6)
    p.curve(lambda x: partial(x, 3), -1.1 * pi, 1.1 * pi, AMB, 1.7)
    p.curve(lambda x: partial(x, 9), -1.1 * pi, 1.1 * pi, ACC, 1.9)
    legend = ((TEA, 'K=1', 108), (AMB, 'K=3', 190), (ACC, 'K=9', 272))
    for color, lab, lx in legend:
        f.line(lx, 250, lx + 22, 250, color, 2.2)
        f.text(lx + 28, 254, lab, 11, MUT, 'start', '600')
    f.line(360, 250, 382, 250, MUT, 1.4, '6 4')
    f.text(388, 254, '理想方波', 11, MUT)
    f.text(300, 282, '方波 = 奇次谐波之和；跳变处的过冲不随项数消失（吉布斯现象）', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 9：特征向量 ====================
def d_eigen():
    f = Fig()
    p = Plot(f, 58, 24, 360, 250, (-0.9, 3.5), (-1.5, 2.4))
    p.axes('x', 'y')
    vx, vy = 1.0, 0.55
    p.arrow(0, 0, vx, vy, ACC, 3.2, 9)
    p.arrow(0, 0, 2 * vx, 2 * vy, TEA, 1.8, 9, dash='6 4')
    p.label(vx, vy, 'v', 12, ACC, 'end', -8, 14)
    p.label(2 * vx, 2 * vy, 'Av = 2v', 12, TEA, 'start', 8, -6)
    wx, wy = 1.5, -0.7
    ax, ay = 2.2, 0.25
    p.arrow(0, 0, wx, wy, AMB, 1.8, 8)
    p.arrow(0, 0, ax, ay, MUT, 1.8, 8)
    p.label(wx, wy, 'w', 12, AMB, 'end', -6, 6)
    p.label(ax, ay, 'Aw', 12, MUT, 'start', 8, 12)
    p.dot(0, 0, 2.6, STRONG)
    f.text(300, 292, 'A 把 v 拉长为 2 倍但方向不变（特征向量），把 w 转了个方向', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 10：SVD ====================
def d_svd():
    f = Fig()
    f.text(58, 26, '单位圆', 11.5, MUT, 'middle')
    cx, cy, r = 92, 120, 52
    f.add((cx - r, cy - r, cx + r, cy + r),
          '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="2"/>' % (n(cx), n(cy), n(r), ACC))
    f.arrow(cx, cy, cx + r, cy, TEA, 1.6, 7)
    f.arrow(cx, cy, cx, cy - r, AMB, 1.6, 7)
    f.text(cx + r + 2, cy + 4, 'v₁', 10.5, TEA)
    f.text(cx + 4, cy - r - 4, 'v₂', 10.5, AMB)
    f.text(92, 196, 'Vᵀ：旋转', 11, MUT, 'middle')
    f.arrow(160, 120, 212, 120, MUT, 1.8, 8)
    f.text(186, 108, 'A', 13, ACC, 'middle', '700')
    f.text(186, 138, '= UΣVᵀ', 11, MUT, 'middle')
    # 右侧椭圆
    f.text(300, 26, '像：椭圆', 11.5, MUT, 'middle')
    ex, ey, a, b = 320, 120, 96, 42
    pts = [(ex + a * math.cos(t), ey + b * math.sin(t)) for t in [i * 2 * math.pi / 140 for i in range(141)]]
    f.path(pts, ACC, 2)
    f.arrow(ex, ey, ex + a, ey, TEA, 1.6, 7)
    f.arrow(ex, ey, ex, ey - b, AMB, 1.6, 7)
    f.text(ex + a + 2, ey + 4, 'σ₁v₁', 10.5, TEA)
    f.text(ex + 4, ey - b - 4, 'σ₂v₂', 10.5, AMB)
    f.text(320, 196, 'Σ：沿两个正交方向伸缩', 11, MUT, 'middle')
    f.text(56, 236, 'SVD：任意矩阵 = 旋转 · 拉伸 · 旋转；σ₁ 是最大放大倍数', 11.5, MUT)
    return f.wrap()


# ==================== 图 11：最短路径 ====================
def d_dijkstra():
    f = Fig()
    pos = {'A': (34, 120), 'B': (154, 46), 'C': (154, 194), 'D': (300, 96), 'E': (300, 196), 'F': (424, 120)}
    edges = [('A', 'B', 4), ('A', 'C', 8), ('B', 'C', 1), ('B', 'D', 5), ('C', 'D', 8),
             ('C', 'E', 7), ('D', 'E', 2), ('D', 'F', 9), ('E', 'F', 3)]
    best = {('A', 'B'), ('B', 'C'), ('C', 'E'), ('E', 'F')}
    for u, v, w in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        on = (u, v) in best or (v, u) in best
        f.line(x1, y1, x2, y2, ACC if on else GRID, 2.4 if on else 1.3)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        f.add((mx - 11, my - 12, mx + 11, my + 5),
              '<rect x="%s" y="%s" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/>'
              % (n(mx - 11), n(my - 12)))
        f.text(mx, my + 1, str(w), 10.5, ACC if on else MUT, 'middle', '600')
    for k, (x, y) in pos.items():
        f.add((x - 15, y - 15, x + 15, y + 15),
              '<circle cx="%s" cy="%s" r="14" fill="var(--surface)" stroke="%s" stroke-width="1.8"/>' % (n(x), n(y), STRONG))
        f.text(x, y + 4.5, k, 12, TXT, 'middle', '600')
    f.text(34, 258, '最短路径 A→B→C→E→F，长度 4+1+7+3=15；绕经 D 至少要 18', 11.5, MUT)
    return f.wrap()


# ==================== 图 12：哈斯图 ====================
def d_hasse():
    f = Fig()
    pos = {'12': (150, 34), '4': (72, 116), '6': (150, 116), '2': (104, 196), '3': (196, 196), '1': (150, 268)}
    for a, b in (('12', '4'), ('12', '6'), ('4', '2'), ('6', '2'), ('6', '3'), ('2', '1'), ('3', '1')):
        x1, y1 = pos[a]
        x2, y2 = pos[b]
        f.line(x1, y1, x2, y2, STRONG, 1.6)
    for k, (x, y) in pos.items():
        f.add((x - 13, y - 13, x + 13, y + 13),
              '<circle cx="%s" cy="%s" r="12" fill="var(--surface)" stroke="%s" stroke-width="1.6"/>' % (n(x), n(y), ACC if k in ('12', '1') else STRONG))
        f.text(x, y + 4, k, 11.5, ACC if k in ('12', '1') else TXT, 'middle', '600')
    f.text(214, 32, '12 = 最大元', 10.5, ACC)
    f.text(232, 276, '1 = 最小元', 10.5, ACC)
    f.text(26, 300, '哈斯图省掉自反与传递的边，只画「紧邻」的覆盖关系', 11.5, MUT)
    return f.wrap()


# ==================== 图 13：正态分布 ====================
def d_normal():
    f = Fig()
    p = Plot(f, 58, 26, 470, 210, (-4.2, 4.2), (0, 0.82))

    def pdf(x, s):
        return math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))

    p.axes('x', '')
    xs = [(-1 + 2 * i / 80) for i in range(81)]
    poly = [p.P(-1, 0)] + [p.P(x, pdf(x, 1)) for x in xs] + [p.P(1, 0)]
    dstr = 'M ' + ' L '.join('%s %s' % (n(x), n(y)) for x, y in poly) + ' Z'
    f.add((min(x for x, _ in poly), min(y for _, y in poly), max(x for x, _ in poly), max(y for _, y in poly)),
          '<path d="%s" fill="%s" opacity="0.14" stroke="none"/>' % (dstr, ACC))
    for s, color, dash in ((1.6, MUT, '5 4'), (1.0, ACC, None), (0.55, AMB, '5 4')):
        p.curve(lambda x, s=s: pdf(x, s), -4.2, 4.2, color, 2.2 if s == 1 else 1.6, dash=dash)
    p.vline(-1, TEA, '3 3', 1.0)
    p.vline(1, TEA, '3 3', 1.0)
    f.text(p.X(1) + 5, p.Y(0.24), '+σ', 11, TEA)
    f.text(p.X(-1) - 5, p.Y(0.24), '−σ', 11, TEA, 'end')
    f.text(p.X(0), p.Y(0.075), '约 68%', 11.5, 'var(--accent-2)', 'middle', '600')
    legend = ((MUT, 'σ=1.6', 46), (ACC, 'σ=1', 168), (AMB, 'σ=0.55', 268))
    for color, lab, lx in legend:
        f.line(lx, 262, lx + 22, 262, color, 2.0)
        f.text(lx + 28, 266, lab, 11, MUT, 'start', '600')
    f.text(300, 296, 'σ 越大越矮胖：曲线下面积恒为 1，所以只能往两边摊', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 14：大数定律 ====================
def d_lln():
    f = Fig()
    p = Plot(f, 62, 26, 470, 206, (0, 82), (0, 1.0))
    p.axes('n', '频率')
    xs = list(range(8, 82))
    up, dn = [], []
    for x in xs:
        b = 1.0 / math.sqrt(x)
        up.append(p.P(x, min(0.99, 0.5 + b)))
        dn.append(p.P(x, max(0.01, 0.5 - b)))
    f.path(up + dn[::-1], 'none', 0, fill=TEA, close=True, opacity=0.13)
    f.path(up, TEA, 1.2, '4 4')
    f.path(dn, TEA, 1.2, '4 4')
    seq = []
    for x in xs:
        v = 0.5 + 0.22 * math.cos(x / 2.4) / math.sqrt(x - 2) + 0.10 * math.sin(x * 1.9) / math.sqrt(x - 2)
        seq.append(p.P(x, v))
    f.path(seq, ACC, 1.9)
    p.hline(0.5, AMB, '7 4', 1.6)
    f.text(p.X(78), p.Y(0.5) - 13, 'p = 0.5', 11.5, AMB, 'end', '600')
    f.text(p.X(46), p.Y(0.5 + 1.0 / math.sqrt(46)) - 7, '±1/√n', 10.5, TEA, 'middle')
    f.text(300, 272, '试验次数越多，频率越贴住真实概率；带宽按 1/√n 收缩', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 15：马尔可夫链 ====================
def d_markov():
    f = Fig()
    pos = {'晴': (66, 118), '阴': (306, 46), '雨': (306, 208)}

    labels = []

    def edge(a, b, label, off=0, at=0.52):
        x1, y1 = pos[a]
        x2, y2 = pos[b]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        px, py = -uy * off, ux * off
        sx, sy = x1 + ux * 26 + px, y1 + uy * 26 + py
        ex, ey = x2 - ux * 28 + px, y2 - uy * 28 + py
        f.arrow(sx, sy, ex, ey, MUT, 1.6, 7)
        labels.append((sx + (ex - sx) * at, sy + (ey - sy) * at, label))

    for k, (x, y) in pos.items():
        f.add((x - 21, y - 21, x + 21, y + 21),
              '<circle cx="%s" cy="%s" r="21" fill="var(--surface)" stroke="%s" stroke-width="2"/>' % (n(x), n(y), ACC))
        f.text(x, y + 5, k, 13.5, TXT, 'middle', '600')
    edge('晴', '阴', '0.5', 9)
    edge('阴', '晴', '0.3', 9)
    edge('晴', '雨', '0.2', 9)
    edge('雨', '晴', '0.4', 9)
    edge('阴', '雨', '0.7', 12, 0.34)
    edge('雨', '阴', '0.6', 12, 0.66)
    for lx, ly, label in labels:
        f.add((lx - 13, ly - 14, lx + 13, ly + 4),
              '<rect x="%s" y="%s" width="26" height="18" rx="9" fill="var(--surface)" stroke="none"/>'
              % (n(lx - 13), n(ly - 14)))
        f.text(lx, ly + 1, label, 10.5, ACC, 'middle', '600')
    f.text(40, 40, '这里只画状态间的转移，自环（留在原地）从略', 10.5, MUT)
    f.text(40, 272, '每一行三个转移概率之和为 1；矩阵 P 的每行元素加起来等于 1', 11.5, MUT)
    return f.wrap()


# ==================== 图 16：牛顿法 ====================
def d_newton():
    f = Fig()
    p = Plot(f, 58, 26, 372, 250, (1.05, 2.2), (-0.75, 2.3))
    y0, x0 = p.axes('x', 'y')
    p.curve(lambda x: x * x - 2, 1.06, 2.16, ACC, 2.4)
    x = 2.0
    colors = (AMB, TEA)
    for i in range(2):
        yv = x * x - 2
        k = 2 * x
        xn = x - yv / k
        # 切线延长到交点左侧，长度足够看清「直」与「弯」的差别
        left = xn - 0.34
        p.seg(left, yv + k * (left - x), x, yv, colors[i], 1.6, '5 4')
        p.dot(x, yv, 3.4, colors[i])
        p.seg(x, 0, x, yv, GRID, 1.0, '3 3')
        p.label(x, 0, 'x%d' % i, 11, colors[i], 'middle', 0, 19)
        p.dot(xn, 0, 3.0, colors[i])
        x = xn
    p.dot(math.sqrt(2), 0, 3.8, ACC)
    p.seg(math.sqrt(2), 0, math.sqrt(2), 1.4, ACC, 1.1, '2 3')
    p.label(math.sqrt(2), 0, '√2', 11, ACC, 'end', -5, -10)
    f.text(p.X(1.08), p.Y(1.85), '切线延长后与曲线明显分开', 10.5, MUT)
    f.text(300, 290, '在 x₀ 处作切线，切线与 x 轴的交点就是下一次迭代值', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 17：训练闭环 ====================
def d_ai_loop():
    f = Fig()
    f.text(300, 22, '前向：算出预测，再算损失', 10.5, MUT, 'middle')
    f.box(20, 42, 112, 52, '数据 x', STRONG, 'var(--surface)', 12, TXT, '一批样本')
    f.box(178, 42, 152, 52, '模型 f_θ', ACC, 'var(--surface)', 12, TXT, 'W₂σ(W₁x + b)')
    f.box(376, 42, 108, 52, '预测 ŷ', STRONG, 'var(--surface)', 12, TXT, '前向输出')
    f.box(528, 42, 92, 52, '损失 L', STRONG, 'var(--surface)', 12, TXT, '差多少')
    f.arrow(132, 68, 176, 68, MUT, 1.6, 7)
    f.arrow(330, 68, 374, 68, MUT, 1.6, 7)
    f.arrow(484, 68, 526, 68, MUT, 1.6, 7)
    f.box(478, 178, 142, 52, '梯度 ∇L', AMB, 'var(--surface)', 12, TXT, '反向传播')
    f.box(178, 178, 152, 52, '更新参数', AMB, 'var(--surface)', 12, TXT, 'θ ← θ − η∇L')
    f.arrow(574, 94, 574, 176, AMB, 1.6, 7)
    f.arrow(478, 204, 332, 204, AMB, 1.6, 7)
    f.arrow(254, 178, 254, 96, AMB, 1.6, 7)
    f.text(556, 142, '反向：算梯度', 10.5, AMB, 'end')
    f.text(404, 172, '链式法则逐层回传', 10.5, AMB, 'middle')
    f.text(240, 130, '参数动了一点', 10.5, AMB, 'end')
    f.text(300, 262, '前向算损失，反向算梯度，优化器按梯度改参数——循环到损失不再下降', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 18：向量夹角与投影 ====================
def d_ai_cos():
    f = Fig()
    p = Plot(f, 70, 30, 330, 296, (-1.4, 2.9), (-1.0, 2.7))
    p.axes('x', 'y')
    ax, ay = 2.2, 1.0
    bx, by = 0.8, 1.9
    t = (ax * bx + ay * by) / (bx * bx + by * by)
    qx, qy = t * bx, t * by
    pts = [(math.cos(i * 2 * math.pi / 120), math.sin(i * 2 * math.pi / 120)) for i in range(121)]
    f.path([p.P(x, y) for x, y in pts], GRID, 1.0, '3 4')
    p.seg(ax, ay, qx, qy, TEA, 1.3, '4 4')
    p.seg(0, 0, qx, qy, TEA, 1.3, '4 4')
    p.dot(qx, qy, 3.0, TEA)
    p.arrow(0, 0, ax, ay, ACC, 2.0, 8)
    p.arrow(0, 0, bx, by, AMB, 2.0, 8)
    p.label(ax, ay, 'a', 13, ACC, 'start', 11, 16)
    p.label(bx, by, 'b', 13, AMB, 'start', 8, -5)
    ang_a = math.atan2(ay, ax)
    ang_b = math.atan2(by, bx)
    arc = []
    for i in range(25):
        u = ang_a + (ang_b - ang_a) * i / 24
        arc.append(p.P(0.62 * math.cos(u), 0.62 * math.sin(u)))
    f.path(arc, MUT, 1.2)
    tm = (ang_a + ang_b) / 2
    p.label(0.88 * math.cos(tm), 0.88 * math.sin(tm), 'θ', 12, MUT, 'middle', 0, 4)
    f.text(p.X(1.35), p.Y(0.10), 'cos θ = 0.74', 11.5, MUT)
    f.text(300, 352, '夹角越小越相似；虚线是 a 在 b 上的投影，长度正是 a·b/|b|', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 19：两个学习率的下降轨迹 ====================
def d_ai_gd():
    f = Fig()
    p = Plot(f, 66, 28, 372, 288, (-2.35, 2.35), (-1.45, 1.45))
    p.axes('θ₁', 'θ₂')
    for c in (0.4, 1.0, 1.8, 2.8, 4.0):
        a, b = math.sqrt(c), math.sqrt(c) / 2
        e = [(a * math.cos(i * 2 * math.pi / 160), b * math.sin(i * 2 * math.pi / 160)) for i in range(161)]
        f.path([p.P(x, y) for x, y in e], GRID, 1.1)
    p.dot(0, 0, 3.2, STRONG)

    def run(eta, steps):
        x, y, xs, ys = 1.9, 1.05, [1.9], [1.05]
        for _ in range(steps):
            x, y = x - eta * 2 * x, y - eta * 8 * y
            xs.append(x)
            ys.append(y)
        return xs, ys

    for eta, col, dash, steps in ((0.06, ACC, None, 14), (0.19, AMB, '5 4', 9)):
        xs, ys = run(eta, steps)
        f.path([p.P(x, y) for x, y in zip(xs, ys)], col, 1.8, dash)
        for x, y in zip(xs, ys):
            p.dot(x, y, 2.2, col)
    p.label(1.9, 1.05, '同一起点', 10.5, MUT, 'start', 6, -10)
    lx, ly = p.X(-2.18), p.Y(1.34)
    f.line(lx, ly, lx + 26, ly, ACC, 2.0)
    f.text(lx + 32, ly + 4, 'η = 0.06', 11, ACC, 'start', '600')
    f.line(lx, ly + 22, lx + 26, ly + 22, AMB, 2.0, '5 4')
    f.text(lx + 32, ly + 26, 'η = 0.19', 11, AMB, 'start', '600')
    f.text(300, 336, '同一张损失曲面：小步长一路下坡，大步长在陡的方向来回越界', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 20：注意力权重矩阵 ====================
def d_ai_attn():
    f = Fig()
    toks = ['我', '爱', '学', '数学']
    W = [[0.55, 0.20, 0.10, 0.15],
         [0.25, 0.45, 0.18, 0.12],
         [0.10, 0.20, 0.40, 0.30],
         [0.08, 0.12, 0.32, 0.48]]
    cw, chh, gx, gy = 74, 34, 74, 64
    f.text(gx + 2 * cw - 1, 34, '键 K', 11, MUT, 'middle', '600')
    for j, t in enumerate(toks):
        f.text(gx + j * cw + 35, gy - 11, t, 12, MUT, 'middle')
    for i, row in enumerate(W):
        f.text(gx - 12, gy + i * chh + chh / 2 + 4, toks[i], 12, MUT, 'end')
        for j, w in enumerate(row):
            x = gx + j * cw
            y = gy + i * chh
            f.add((x, y, x + cw - 3, y + chh - 3),
                  '<rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="%s" opacity="%s" stroke="none"/>'
                  % (n(x), n(y), n(cw - 3), n(chh - 3), ACC, n(0.10 + 0.85 * w)))
            strong = abs(w - max(row)) < 1e-9
            f.text(x + (cw - 3) / 2, y + chh / 2 + 4, '%.2f' % w, 11,
                   TXT if strong else MUT, 'middle', '700' if strong else None)
            if strong:
                f.add((x, y, x + cw - 3, y + chh - 3),
                      '<rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="none" stroke="%s" stroke-width="1.8"/>'
                      % (n(x), n(y), n(cw - 3), n(chh - 3), STRONG))
    f.text(gx + 4 * cw + 6, gy + 2 * chh + 4, '行和 = 1', 11, MUT)
    f.text(gx + 2 * cw, gy + 4 * chh + 26, '左边是查询、上面是键；颜色越深权重越大，每行和为 1', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 21：温度对分布的影响 ====================
def d_ai_temp():
    f = Fig()
    z = [2.2, 1.4, 0.6, 0.0, -0.8]

    def sm(T):
        e = [math.exp(v / T) for v in z]
        s = sum(e)
        return [v / s for v in e]

    base = 214
    f.line(24, base, 592, base, STRONG, 1.5)
    for k, T in enumerate((0.5, 1.0, 2.0)):
        ps = sm(T)
        x0 = 44 + k * 190
        f.text(x0 + 64, 36, 'T = %s' % ('0.5' if k == 0 else ('1' if k == 1 else '2')), 12, TXT, 'middle', '600')
        for i, pr in enumerate(ps):
            h = pr * 172
            x = x0 + i * 26
            f.add((x, base - h, x + 20, base),
                  '<rect x="%s" y="%s" width="20" height="%s" rx="3" fill="%s" opacity="%s" stroke="none"/>'
                  % (n(x), n(base - h), n(h), ACC, n(0.35 + 0.6 * pr)))
            f.text(x + 10, base + 16, 'ABCDE'[i], 10.5, MUT, 'middle')
        i = ps.index(max(ps))
        f.text(x0 + i * 26 + 10, base - ps[i] * 172 - 8, '%.2f' % ps[i], 10.5, ACC, 'middle', '600')
    f.text(300, 268, '温度越低越尖、越高越平；概率最大的那一项始终没变', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 图 22：过拟合与验证误差 ====================
def d_ai_overfit():
    f = Fig()
    p = Plot(f, 66, 30, 466, 248, (0, 10), (0, 0.72))
    p.axes('模型复杂度', '')

    def tr(x):
        return 0.52 * math.exp(-x / 2.1) + 0.05

    def va(x):
        return 0.56 * math.exp(-x / 1.6) + 0.075 + 0.0105 * max(0.0, x - 4.4) ** 2

    p.band(3.5, 0, 5.5, 0.72, TEA, 0.07)
    yl = p.Y(0.40)
    f.add((26, yl - 10, 46, yl + 10),
          '<text x="34" y="%s" font-size="11" fill="%s" stroke="none" '
          'transform="rotate(-90 34 %s)" text-anchor="middle">误差</text>' % (n(yl + 4), MUT, n(yl + 4)))
    p.curve(tr, 0.1, 10, ACC, 2.2)
    p.curve(va, 0.1, 10, AMB, 2.2)
    p.vline(4.4, TEA, '5 4', 1.3)
    f.text(p.X(4.4) + 6, p.Y(0.64), '最优复杂度', 11, TEA, 'start', '600')
    f.text(p.X(9.8), p.Y(tr(9.8)) - 14, '训练误差', 11, ACC, 'end', '600')
    f.text(p.X(9.8), p.Y(va(9.8)) - 14, '验证误差', 11, AMB, 'end', '600')
    f.text(300, 334, '复杂度上去训练误差一直降，验证误差先降后升——谷底就是该停的地方', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：函数从公式到映射 ====================
def d_gs_mapping():
    f = Fig()
    f.text(300, 22, '同一个函数，两种看法', 13, TXT, 'middle', '600')
    f.add((40, 40, 250, 250), '<ellipse cx="145" cy="150" rx="78" ry="104" fill="none" stroke="%s" stroke-width="1.5"/>' % STRONG)
    f.add((350, 40, 560, 250), '<ellipse cx="455" cy="150" rx="78" ry="104" fill="none" stroke="%s" stroke-width="1.5"/>' % STRONG)
    f.text(145, 38, '定义域 D', 12, MUT, 'middle', '600')
    f.text(455, 38, '值域（含在陪域里）', 12, MUT, 'middle', '600')
    pairs = [(88, 92), (122, 140), (168, 140), (205, 196)]
    for i, (ys, yt) in enumerate(pairs):
        f.dot(145, ys, 3.4, ACC)
        f.dot(455, yt, 3.4, TEA)
        f.arrow(152, ys, 448, yt, AMB if i == 2 else MUT, 1.2, 7)
    f.text(300, 76, '每个输入恰好一个输出', 11.5, MUT, 'middle')
    f.text(300, 162, '两个不同输入可以指向同一个输出', 11, AMB, 'middle')
    f.text(300, 232, '不要求「有公式」，也不要求「能画出来」', 11.5, MUT, 'middle')
    f.text(300, 276, '高中把函数当公式，大学把它当「集合之间的对应」——'
                     '分段、递归、只存在而写不出的函数都合法', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：三类间断点 ====================
def d_gs_discont():
    f = Fig()
    f.text(300, 20, '三类间断点，看左右极限就能分', 13, TXT, 'middle', '600')
    # 可去
    p1 = Plot(f, 44, 40, 150, 150, (-1.6, 1.6), (-0.6, 2.4))
    p1.axes()
    p1.curve(lambda x: x + 1, -1.5, 1.5, ACC, 2.0)
    f.add((p1.X(0) - 4, p1.Y(1) - 4, p1.X(0) + 4, p1.Y(1) + 4),
          '<circle cx="%s" cy="%s" r="3.6" fill="var(--bg)" stroke="%s" stroke-width="1.8"/>'
          % (n(p1.X(0)), n(p1.Y(1)), ACC))
    f.text(119, 208, '可去间断点', 12, ACC, 'middle', '600')
    f.text(119, 226, '左右极限相等', 11, MUT, 'middle')
    f.text(119, 242, '补一个值就连续', 11, MUT, 'middle')
    # 跳跃
    p2 = Plot(f, 225, 40, 150, 150, (-1.6, 1.6), (-0.6, 2.4))
    p2.axes()
    p2.curve(lambda x: 0.4, -1.5, -0.02, TEA, 2.0)
    p2.curve(lambda x: 1.8, 0.02, 1.5, TEA, 2.0)
    f.dot(p2.X(0), p2.Y(0.4), 3.2, TEA)
    f.add((p2.X(0) - 4, p2.Y(1.8) - 4, p2.X(0) + 4, p2.Y(1.8) + 4),
          '<circle cx="%s" cy="%s" r="3.6" fill="var(--bg)" stroke="%s" stroke-width="1.8"/>'
          % (n(p2.X(0)), n(p2.Y(1.8)), TEA))
    f.text(300, 208, '跳跃间断点', 12, TEA, 'middle', '600')
    f.text(300, 226, '左右极限都在', 11, MUT, 'middle')
    f.text(300, 242, '但不相等，补不回来', 11, MUT, 'middle')
    # 无穷
    p3 = Plot(f, 406, 40, 150, 150, (-1.6, 1.6), (-0.6, 2.4))
    p3.axes()
    p3.curve(lambda x: 0.25 / (x * x) if abs(x) > 1e-6 else None, -1.5, -0.05, AMB, 2.0)
    p3.curve(lambda x: 0.25 / (x * x) if abs(x) > 1e-6 else None, 0.05, 1.5, AMB, 2.0)
    p3.vline(0, AMB, '4 4', 1.2)
    f.text(481, 208, '无穷间断点', 12, AMB, 'middle', '600')
    f.text(481, 226, '至少一侧趋于无穷', 11, MUT, 'middle')
    f.text(481, 242, '属于第二类', 11, MUT, 'middle')
    f.text(300, 274, '前两类叫第一类（左右极限都存在），其余统称第二类', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：f 与 f' 对齐读单调与极值 ====================
def d_gs_mono():
    f = Fig()
    import math as _m
    fn = lambda x: x ** 3 / 3 - x
    dfn = lambda x: x * x - 1
    f.text(300, 20, "把 f 和 f' 上下对齐，单调与极值一眼可见", 13, TXT, 'middle', '600')
    pa = Plot(f, 62, 36, 470, 120, (-2.3, 2.3), (-1.5, 1.5))
    pa.axes('', 'f')
    pa.curve(fn, -2.2, 2.2, ACC, 2.3)
    for xv, nm in ((-1.0, '极大'), (1.0, '极小')):
        pa.dot(xv, fn(xv), 3.4, AMB)
        pa.label(xv, fn(xv), nm, 11, AMB, 'middle', 0, -10 if xv < 0 else 22)
    pa.vline(-1, MUT, '4 4', 1.0)
    pa.vline(1, MUT, '4 4', 1.0)
    pb = Plot(f, 62, 186, 470, 110, (-2.3, 2.3), (-1.3, 3.4))
    pb.axes('x', "f'")
    pb.curve(dfn, -2.2, 2.2, TEA, 2.3)
    pb.hline(0, STRONG, None, 1.2)
    pb.vline(-1, MUT, '4 4', 1.0)
    pb.vline(1, MUT, '4 4', 1.0)
    pb.dot(-1, 0, 3.2, AMB)
    pb.dot(1, 0, 3.2, AMB)
    f.text(pb.X(-1.65), pb.Y(2.3), "f'>0 增", 11, TEA, 'middle', '600')
    f.text(pb.X(0), pb.Y(-0.75), "f'<0 减", 11, TEA, 'middle', '600')
    f.text(pb.X(1.65), pb.Y(2.3), "f'>0 增", 11, TEA, 'middle', '600')
    f.text(300, 320, "f' 变号的点才是极值点；f'=0 但不变号（如 x³ 在 0 处）只是驻点", 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：原函数族差一个常数 ====================
def d_gs_antideriv():
    f = Fig()
    f.text(300, 20, '不定积分不是一条曲线，是一族', 13, TXT, 'middle', '600')
    p = Plot(f, 62, 36, 470, 214, (-1.9, 1.9), (-2.2, 3.4))
    p.axes('x', 'y')
    base = lambda x: x * x
    for c, col in ((1.2, MUT), (0.6, MUT), (0.0, ACC), (-0.6, MUT), (-1.2, MUT)):
        p.curve(lambda x, c=c: base(x) + c, -1.8, 1.8, col, 2.2 if c == 0 else 1.3,
                dash=None if c == 0 else '5 4')
    x1 = 0.9
    for c in (1.2, 0.0, -1.2):
        y = base(x1) + c
        p.seg(x1 - 0.55, y - 2 * x1 * 0.55, x1 + 0.55, y + 2 * x1 * 0.55, AMB, 1.5)
        p.dot(x1, y, 2.8, AMB)
    f.text(p.X(1.72), p.Y(base(1.72) + 1.2), 'C=1.2', 10.5, MUT, 'end')
    f.text(p.X(1.72), p.Y(base(1.72)), 'C=0', 10.5, ACC, 'end', '600')
    f.text(p.X(0.1), p.Y(2.95), '同一个 x 处，三条曲线的切线斜率完全相同', 11, AMB, 'start')
    f.text(300, 274, "所以 ∫2x dx = x²+C：导数相同的函数之间只差常数，C 不是可省的装饰", 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：等价无穷小在加减里翻车 ====================
def d_gs_equiv():
    f = Fig()
    import math as _m
    f.text(300, 20, '乘除里能换，加减里不能换', 13, TXT, 'middle', '600')
    p = Plot(f, 66, 38, 466, 206, (0, 1.0), (-0.18, 0.02))
    p.axes('x', '')
    p.curve(lambda x: _m.sin(x) - x, 0, 1.0, ACC, 2.4)
    p.curve(lambda x: -x ** 3 / 6, 0, 1.0, TEA, 2.0, dash='6 4')
    p.curve(lambda x: 0.0, 0, 1.0, AMB, 2.0, dash='3 3')
    f.text(p.X(0.78), p.Y(-0.055), 'sin x − x', 11.5, ACC, 'middle', '600')
    f.text(p.X(0.93), p.Y(-0.135), '−x³/6', 11.5, TEA, 'middle', '600')
    f.text(p.X(0.42), p.Y(-0.013), '若把 sin x 换成 x，结果恒为 0', 11, AMB, 'middle', '600')
    p.dot(0.6, _m.sin(0.6) - 0.6, 3.0, ACC)
    p.dot(0.6, -0.6 ** 3 / 6, 3.0, TEA)
    f.text(300, 268, 'x=0.6 时真值 −0.0354，−x³/6 给 −0.0360，而「替换成 0」偏差 100%', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：一道题的判断流水线 ====================
def d_gs_pipeline():
    f = Fig()
    f.text(300, 20, '拿到题先问四句话，再动笔', 13, TXT, 'middle', '600')
    steps = [('① 这是什么对象', '极限 / 导数 / 积分 / 级数'),
             ('② 直接代入行吗', '行就结束，不行记下未定式类型'),
             ('③ 该用哪条工具', '因式分解 · 等价无穷小 · 洛必达 · 泰勒'),
             ('④ 结果合理吗', '量纲、符号、特殊值各验一次')]
    y = 42
    for i, (a, b) in enumerate(steps):
        col = (ACC, TEA, AMB, ACC)[i]
        f.box(70, y, 212, 46, a, col, 'none', 12, TXT)
        f.text(298, y + 20, b, 11.5, MUT, 'start')
        if i < 3:
            f.arrow(176, y + 46, 176, y + 62, MUT, 1.3, 7)
        y += 62
    f.text(300, 308, '④ 最容易被跳过，却是唯一能自己发现算错的一步', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：偏导数是沿坐标方向切一刀 ====================
def d_gs_partial():
    f = Fig()
    f.text(300, 20, '偏导数 = 固定另一个变量，切出一条一元曲线', 13, TXT, 'middle', '600')
    p = Plot(f, 60, 40, 230, 210, (-2.2, 2.2), (-2.2, 2.2))
    p.axes('x', 'y')
    for r, col in ((0.6, MUT), (1.1, MUT), (1.6, ACC), (2.05, MUT)):
        pts = []
        for i in range(97):
            a = i / 96.0 * 6.2832
            pts.append(p.P(r * 1.25 * __import__('math').cos(a), r * __import__('math').sin(a)))
        f.path(pts, col, 1.7 if col == ACC else 1.1)
    p.dot(0.9, 0.8, 3.4, AMB)
    p.seg(-0.5, 0.8, 2.1, 0.8, AMB, 1.6, '5 4')
    p.seg(0.9, -0.6, 0.9, 2.0, TEA, 1.6, '5 4')
    f.text(p.X(2.08), p.Y(0.8) - 7, 'y 固定 → ∂f/∂x', 11, AMB, 'end', '600')
    f.text(p.X(0.95), p.Y(2.08), 'x 固定 → ∂f/∂y', 11, TEA, 'start', '600')
    f.text(175, 272, '等高线图：每条圈是一个高度', 11, MUT, 'middle')
    f.box(325, 70, 230, 48, '两个偏导都存在', ACC, 'none', 12, TXT)
    f.arrow(440, 118, 440, 140, MUT, 1.3, 7)
    f.box(325, 142, 230, 48, '却可能不可微', AMB, 'none', 12, TXT)
    f.text(440, 212, '偏导只看两个方向', 11.5, MUT, 'middle')
    f.text(440, 232, '可微要求所有方向一起逼近', 11.5, MUT, 'middle')
    f.text(440, 258, '这就是一元与多元最大的分叉', 11.5, AMB, 'middle', '600')
    f.text(300, 300, '一元里「可导」和「可微」是一回事，多元里不是', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：方向场与积分曲线 ====================
def d_gs_slopefield():
    f = Fig()
    import math as _m
    f.text(300, 20, "方向场：每点画一小段斜率 y'，曲线顺着它走", 13, TXT, 'middle', '600')
    p = Plot(f, 62, 38, 470, 214, (-0.15, 3.1), (-0.15, 2.1))
    p.axes('x', 'y')
    for i in range(13):
        for j in range(8):
            x = 0.1 + i * 0.235
            y = 0.1 + j * 0.25
            s = y * (1 - y / 1.6)
            dx = 0.085
            dy = s * dx
            m = _m.hypot(dx, dy)
            dx, dy = dx / m * 0.1, dy / m * 0.1
            p.seg(x - dx, y - dy, x + dx, y + dy, MUT, 1.0)
    for y0v, col in ((0.18, ACC), (0.75, TEA), (1.95, AMB)):
        pts = []
        y = y0v
        x = 0.0
        while x <= 3.05:
            pts.append(p.P(x, y))
            y += y * (1 - y / 1.6) * 0.02
            x += 0.02
        f.path(pts, col, 2.1)
    p.hline(1.6, STRONG, '5 4', 1.3)
    f.text(p.X(3.0), p.Y(1.68), 'y=1.6 平衡解', 11, TXT, 'end', '600')
    f.text(300, 276, '不解方程也能看出走向：这类方程的解都被吸向 y=1.6', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：点到平面的距离就是投影 ====================
def d_gs_dist():
    f = Fig()
    f.text(300, 20, '点到平面的距离，是向量在法向量上的投影长', 13, TXT, 'middle', '600')
    f.add((60, 150, 540, 240),
          '<path d="M 80 230 L 300 174 L 540 198 L 320 254 Z" fill="%s" opacity="0.10" stroke="%s" stroke-width="1.4"/>'
          % (ACC, ACC))
    f.text(100, 248, '平面 π：Ax+By+Cz+D=0', 11.5, ACC, 'start', '600')
    f.dot(318, 74, 4.0, AMB)
    f.text(318, 62, 'P₀(x₀,y₀,z₀)', 11.5, AMB, 'middle', '600')
    f.dot(300, 204, 3.6, TEA)
    f.text(272, 222, 'Q 垂足', 11, TEA, 'end')
    f.line(318, 80, 300, 200, AMB, 1.6, '5 4')
    f.text(330, 142, 'd', 13, AMB, 'start', '600')
    f.arrow(300, 204, 352, 108, TEA, 1.8, 9)
    f.text(362, 118, '法向量 n=(A,B,C)', 11.5, TEA, 'start', '600')
    f.text(160, 112, 'd = |A x₀ + B y₀ + C z₀ + D| / √(A²+B²+C²)', 12, TXT, 'start', '600')
    f.text(160, 132, '分子是「把 P₀ 代进平面方程」，分母是法向量长度', 11, MUT, 'start')
    f.text(300, 284, '记不住公式就记这句话：代入值除以法向量的模', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 高数：泰勒多项式逐阶逼近 ====================
def d_gs_taylor():
    f = Fig()
    import math as _m
    f.text(300, 20, '阶数越高，贴合的区间越宽', 13, TXT, 'middle', '600')
    p = Plot(f, 62, 38, 470, 214, (-4.2, 4.2), (-2.2, 2.2))
    p.axes('x', 'y')
    p.curve(_m.sin, -4.1, 4.1, ACC, 2.5)
    p.curve(lambda x: x, -4.1, 4.1, MUT, 1.5, dash='5 4')
    p.curve(lambda x: x - x ** 3 / 6, -4.1, 4.1, TEA, 1.7, dash='6 4')
    p.curve(lambda x: x - x ** 3 / 6 + x ** 5 / 120, -4.1, 4.1, AMB, 1.7)
    f.text(p.X(2.0), p.Y(1.42), 'sin x', 11.5, ACC, 'middle', '600')
    f.text(p.X(1.55), p.Y(2.05), '1 阶：x', 11, MUT, 'middle', '600')
    f.text(p.X(-2.5), p.Y(1.75), '3 阶', 11, TEA, 'middle', '600')
    f.text(p.X(3.35), p.Y(0.55), '5 阶', 11, AMB, 'middle', '600')
    p.dot(1, _m.sin(1), 2.8, ACC)
    f.text(300, 276, 'x=1 处：1 阶差 0.159，3 阶差 0.0081，5 阶差 0.00020——每加两阶精度提高约两个数量级', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 登记表 ====================
FIGURES = {
    'gaoshu/taylor': [(('## 一、',), d_gs_taylor)],
    'gaoshu/space-geom': [(('## 三、',), d_gs_dist)],
    'gaoshu/ode': [(('## 二、',), d_gs_slopefield)],
    'gaoshu/multivar': [(('## 一、',), d_gs_partial)],
    'gaoshu/map': [(('## 四、',), d_gs_pipeline)],
    'gaoshu/limit': [(('## 四、',), d_gs_equiv)],
    'gaoshu/integral': [(('## 一、',), d_gs_antideriv)],
    'gaoshu/deriv-app': [(('## 二、',), d_gs_mono)],
    'gaoshu/continuous': [(('## 二、',), d_gs_discont)],
    'gaoshu/bridge': [(('## 二、',), d_gs_mapping)],
    'gaoshu/derivative': [(('## 一、', '## 二、'), d_secant)],
    'gaoshu/epsilon': [(('## 二、', '## 三、'), d_epsilon)],
    'gaoshu/definite': [(('## 一、', '## 二、'), d_riemann)],
    'gaoshu/series': [(('## 三、', '## 四、'), d_series)],
    'gaoshu/gradient': [(('## 二、', '## 三、'), d_gradient)],
    'gaoshu/multiple-integral': [(('## 二、', '## 三、'), d_polar)],
    'gaoshu/curve-surface': [(('## 一、', '## 二、'), d_ftc)],
    'gaoshu/fourier': [(('## 二、', '## 三、'), d_fourier)],
    'xiandai/eigen': [(('## 一、', '## 二、'), d_eigen)],
    'xiandai/svd': [(('## 一、', '## 二、'), d_svd)],
    'lisan/graph-advanced': [(('## 二、', '## 三、'), d_dijkstra)],
    'lisan/lattice': [(('## 一、', '## 二、'), d_hasse)],
    'gailv/continuous-dist': [(('## 二、', '## 三、'), d_normal)],
    'gailv/lln': [(('## 一、', '## 二、'), d_lln)],
    'gailv/markov': [(('## 一、', '## 二、'), d_markov)],
    'applied/numeric': [(('## 一、',), d_newton)],
    'ai/bridge': [(('## 一、',), d_ai_loop)],
    'ai/vector': [(('## 二、',), d_ai_cos)],
    'ai/gradient': [(('## 三、',), d_ai_gd)],
    'ai/attention': [(('## 二、',), d_ai_attn)],
    'ai/sampling': [(('## 一、',), d_ai_temp)],
    'ai/eval': [(('## 一、',), d_ai_overfit)],
}


def strip_svg(text):
    return re.sub(r'```svg\s*\n[\s\S]*?```\n?', '', text)


def main():
    keys = [k for k in sys.argv[1:] if not k.startswith('-')]
    total = 0
    for doc, figs in FIGURES.items():
        if keys and not any(k in doc for k in keys):
            continue
        path = DOCS / (doc + '.md')
        if not path.exists():
            print('SKIP missing', doc)
            continue
        text = path.read_text(encoding='utf-8')
        text = strip_svg(text)
        lines = text.split('\n')
        for anchors, builder in figs:
            svg = builder()
            block = ['```svg', svg, '```', '']
            idx = None
            if '<!--FIG-->' in lines:
                # 页面里显式标了插入位置，优先用它
                at = lines.index('<!--FIG-->') + 1
                lines[at:at] = [''] + block
                continue
            for i, ln in enumerate(lines):
                if any(ln.startswith(a) for a in anchors):
                    idx = i
                    break
            if idx is None:
                print('WARN anchor not found', doc, anchors)
                continue
            # 插到该小节「第一段 / 第一个代码块」之后，避免图跑在定义卡前面
            j = idx + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if lines[j].startswith('```'):
                k = j + 1
                while k < len(lines) and not lines[k].startswith('```'):
                    k += 1
                at = k + 1
            else:
                k = j
                while k < len(lines) and lines[k].strip():
                    k += 1
                at = k
            lines[at:at] = [''] + block
        out = re.sub(r'\n{3,}', '\n\n', '\n'.join(lines))
        path.write_text(out.rstrip() + '\n', encoding='utf-8')
        total += len(figs)
    print('figures written:', total)


if __name__ == '__main__':
    main()
