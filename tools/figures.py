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


# ==================== 线代：方程组的三种看法 ====================
def d_la_views():
    f = Fig()
    f.text(300, 20, '同一个 Ax=b，三种读法各解决一类问题', 13, TXT, 'middle', '600')
    # 行图像
    p1 = Plot(f, 44, 44, 150, 150, (-0.6, 3.4), (-0.6, 3.4))
    p1.axes('x', 'y')
    p1.curve(lambda x: 3 - x, -0.4, 3.3, ACC, 2.0)
    p1.curve(lambda x: (x + 1) / 2.0, -0.4, 3.3, TEA, 2.0)
    p1.dot(5.0 / 3, 4.0 / 3, 3.6, AMB)
    f.text(119, 212, '行图像：两条直线', 12, TXT, 'middle', '600')
    f.text(119, 230, '解 = 交点', 11, MUT, 'middle')
    f.text(119, 248, '适合判断「有没有解」', 11, MUT, 'middle')
    # 列图像
    p2 = Plot(f, 225, 44, 150, 150, (-0.6, 3.4), (-0.6, 3.4))
    p2.axes('', '')
    p2.arrow(0, 0, 1, 2, ACC, 2.0, 8)
    p2.arrow(0, 0, 2.4, 0.6, TEA, 2.0, 8)
    p2.arrow(0, 0, 2.8, 2.3, AMB, 2.2, 9)
    p2.label(1, 2, 'a₁', 11, ACC, 'end', -4, 0)
    p2.label(2.4, 0.6, 'a₂', 11, TEA, 'start', 4, 12)
    p2.label(2.8, 2.3, 'b', 11, AMB, 'start', 4, -2)
    f.text(300, 212, '列图像：列向量组合', 12, TXT, 'middle', '600')
    f.text(300, 230, '解 = 组合系数', 11, MUT, 'middle')
    f.text(300, 248, '适合理解秩与列空间', 11, MUT, 'middle')
    # 变换图像
    f.box(400, 60, 74, 36, 'x', ACC, 'none', 12, TXT)
    f.arrow(478, 78, 516, 78, MUT, 1.6, 8)
    f.box(520, 60, 74, 36, 'b', AMB, 'none', 12, TXT)
    f.text(497, 110, 'A', 13, TEA, 'middle', '600')
    f.text(497, 132, '把 x 搬到 b', 11, MUT, 'middle')
    f.text(497, 162, '问「谁被搬到哪」', 11, MUT, 'middle')
    f.text(497, 182, '就得到特征值', 11, MUT, 'middle')
    f.text(481, 212, '变换图像：A 是动作', 12, TXT, 'middle', '600')
    f.text(481, 230, '解 = 原像', 11, MUT, 'middle')
    f.text(481, 248, '适合特征值与奇异值', 11, MUT, 'middle')
    f.text(300, 278, '题目卡住时换一种读法，往往比硬算更快', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：行列式是面积放大倍数 ====================
def d_la_det():
    f = Fig()
    f.text(300, 20, '二阶行列式 = 单位方格被变换后的面积', 13, TXT, 'middle', '600')
    p1 = Plot(f, 60, 46, 190, 180, (-0.5, 2.6), (-0.5, 2.6))
    p1.axes('x', 'y')
    q = [p1.P(0, 0), p1.P(1, 0), p1.P(1, 1), p1.P(0, 1)]
    f.path(q, ACC, 1.8, fill=ACC, close=True, opacity=0.14)
    f.path(q, ACC, 1.8, close=True)
    p1.arrow(0, 0, 1, 0, ACC, 1.8, 8)
    p1.arrow(0, 0, 0, 1, ACC, 1.8, 8)
    f.text(155, 250, '单位正方形，面积 1', 11.5, ACC, 'middle', '600')
    f.arrow(262, 136, 318, 136, MUT, 1.8, 9)
    f.text(290, 124, 'A', 13, TEA, 'middle', '600')
    p2 = Plot(f, 330, 46, 190, 180, (-0.5, 2.6), (-0.5, 2.6))
    p2.axes('x', 'y')
    a = (2.0, 0.5)
    b = (0.5, 1.5)
    q2 = [p2.P(0, 0), p2.P(*a), p2.P(a[0] + b[0], a[1] + b[1]), p2.P(*b)]
    f.path(q2, AMB, 1.8, fill=AMB, close=True, opacity=0.14)
    f.path(q2, AMB, 1.8, close=True)
    p2.arrow(0, 0, a[0], a[1], AMB, 1.8, 8)
    p2.arrow(0, 0, b[0], b[1], AMB, 1.8, 8)
    f.text(425, 250, '平行四边形，面积 = |det A| = 2.25', 11.5, AMB, 'middle', '600')
    f.text(300, 282, 'det = 0 意味着被压扁成一条线：面积没了，信息也没了，所以不可逆',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：投影与正交分解 ====================
def d_la_proj():
    f = Fig()
    f.text(300, 20, '投影：把 b 拆成「沿 a 的部分」加「垂直的部分」', 13, TXT, 'middle', '600')
    p = Plot(f, 70, 44, 440, 210, (-0.3, 4.6), (-0.3, 2.6))
    p.axes('', '')
    p.arrow(0, 0, 4.2, 0.6, TEA, 2.2, 9)
    p.label(4.2, 0.6, 'a', 12, TEA, 'start', 6, 4)
    p.arrow(0, 0, 2.2, 2.2, ACC, 2.4, 9)
    p.label(2.2, 2.2, 'b', 12, ACC, 'start', 6, -4)
    t = (2.2 * 4.2 + 2.2 * 0.6) / (4.2 ** 2 + 0.6 ** 2)
    px, py = 4.2 * t, 0.6 * t
    p.arrow(0, 0, px, py, AMB, 2.6, 9)
    p.label(px, py, 'proj', 12, AMB, 'middle', -6, 20)
    p.seg(2.2, 2.2, px, py, MUT, 1.6, '5 4')
    p.label((2.2 + px) / 2, (2.2 + py) / 2, 'e = b − proj', 11.5, MUT, 'start', 8, -4)
    d = 0.16
    ux, uy = 4.2 / 4.243, 0.6 / 4.243
    vx, vy = -uy, ux
    f.path([p.P(px + d * ux, py + d * uy),
            p.P(px + d * ux + d * vx, py + d * uy + d * vy),
            p.P(px + d * vx, py + d * vy)], MUT, 1.2)
    f.text(300, 282, 'proj = (aᵀb / aᵀa)·a；误差 e 与 a 垂直——最小二乘就建立在这一点上',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：求逆的增广消元 ====================
def d_la_inverse():
    f = Fig()
    f.text(300, 20, '把 (A | E) 行变换成 (E | A⁻¹)', 13, TXT, 'middle', '600')
    def blk(x, y, w, h, col, lab, sub):
        f.box(x, y, w, h, '', col, 'none')
        f.text(x + w / 2, y + h / 2 - 2, lab, 13, col, 'middle', '600')
        f.text(x + w / 2, y + h / 2 + 16, sub, 10.5, MUT, 'middle')
    blk(60, 56, 100, 70, 'A', '左边是待求矩阵', TXT)
    blk(60, 56, 100, 70, 'A', '左边是待求矩阵', ACC)
    blk(160, 56, 100, 70, 'E', '右边放单位阵', MUT)
    f.text(110, 146, '起点', 11.5, MUT, 'middle')
    f.arrow(272, 91, 330, 91, MUT, 1.8, 9)
    f.text(301, 76, '同一串行变换', 11.5, TEA, 'middle', '600')
    f.text(301, 112, '两边同步做', 11, MUT, 'middle')
    blk(342, 56, 100, 70, 'E', '左边化成单位阵', MUT)
    blk(442, 56, 100, 70, 'A⁻¹', '右边自动变成逆', AMB)
    f.text(492, 146, '终点', 11.5, MUT, 'middle')
    f.text(300, 186, '为什么成立：一串行变换等于左乘某个 P，于是 PA=E 推出 P=A⁻¹',
           11.5, TXT, 'middle', '600')
    f.text(300, 210, '右半边记录的正是这个 P——它一直在"旁听"左边做了什么', 11.5, MUT, 'middle')
    f.text(300, 240, '左边化不成 E（出现全零行）就说明 A 不可逆，此时右半边没有意义',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：Jordan 块的结构 ====================
def d_la_jordan():
    f = Fig()
    f.text(300, 20, '不可对角化时，退而求其次：块对角', 13, TXT, 'middle', '600')
    f.text(150, 52, '能对角化', 12.5, ACC, 'middle', '600')
    for i in range(3):
        for j in range(3):
            on = (i == j)
            col = ACC if on else GRID
            f.add((80 + j * 46, 68 + i * 40, 80 + j * 46 + 42, 68 + i * 40 + 36),
                  '<rect x="%s" y="%s" width="42" height="36" rx="5" fill="%s" opacity="%s" stroke="%s" stroke-width="1.2"/>'
                  % (n(80 + j * 46), n(68 + i * 40), ACC if on else 'none', '0.16' if on else '0', col))
            if on:
                f.text(80 + j * 46 + 21, 68 + i * 40 + 23, 'λ%d' % (i + 1), 12, ACC, 'middle', '600')
    f.text(150, 200, '每个特征值配齐了特征向量', 11, MUT, 'middle')
    f.text(450, 52, '不能对角化', 12.5, AMB, 'middle', '600')
    cells = {(0, 0): 'λ', (0, 1): '1', (1, 1): 'λ', (2, 2): 'λ'}
    for i in range(3):
        for j in range(3):
            v = cells.get((i, j))
            col = AMB if v else GRID
            f.add((380 + j * 46, 68 + i * 40, 380 + j * 46 + 42, 68 + i * 40 + 36),
                  '<rect x="%s" y="%s" width="42" height="36" rx="5" fill="%s" opacity="%s" stroke="%s" stroke-width="1.2"/>'
                  % (n(380 + j * 46), n(68 + i * 40), AMB if v else 'none', '0.16' if v else '0', col))
            if v:
                f.text(380 + j * 46 + 21, 68 + i * 40 + 23, v, 12, AMB, 'middle', '600')
    f.text(450, 200, '对角线上方多出的 1 就是"缺的那个向量"', 11, MUT, 'middle')
    f.text(300, 240, '几何重数 < 代数重数时，特征向量不够用，只能补上广义特征向量',
           11.5, TXT, 'middle', '600')
    f.text(300, 264, 'Jordan 块的大小，正好记录了差了多少个', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：最小二乘的几何 ====================
def d_la_lsq():
    f = Fig()
    f.text(300, 20, '无解时，退而求「误差最小」——把 b 投影到列空间', 13, TXT, 'middle', '600')
    f.add((50, 150, 550, 262),
          '<path d="M 70 244 L 290 184 L 550 210 L 320 270 Z" fill="%s" opacity="0.10" stroke="%s" stroke-width="1.4"/>'
          % (TEA, TEA))
    f.text(96, 262, '列空间 C(A)：Ax 能到达的全部位置', 11.5, TEA, 'start', '600')
    f.dot(310, 66, 4.2, ACC)
    f.text(310, 54, 'b（观测数据，不在平面上）', 11.5, ACC, 'middle', '600')
    f.dot(298, 216, 3.8, AMB)
    f.text(262, 236, 'Ax̂ 投影点', 11.5, AMB, 'end', '600')
    f.line(310, 72, 298, 212, MUT, 1.7, '5 4')
    f.text(322, 146, '残差 e = b − Ax̂', 11.5, MUT, 'start', '600')
    f.text(322, 166, '垂直于整个列空间', 11, MUT, 'start')
    d = 11
    f.path([(298 - d, 212 - 2), (298 - d + 3, 212 - d - 1), (298 + 2, 212 - d - 4)], MUT, 1.2)
    f.text(300, 300, 'Aᵀe = 0 就是正规方程 AᵀAx̂ = Aᵀb 的全部来源', 11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 线代：同一变换在不同基下 ====================
def d_la_basis():
    f = Fig()
    f.text(300, 20, '同一个变换，换组基就换个矩阵', 13, TXT, 'middle', '600')
    f.box(226, 46, 148, 40, '抽象的线性变换 T', ACC, 'none', 12, TXT)
    f.arrow(170, 96, 118, 128, MUT, 1.5, 8)
    f.arrow(430, 96, 482, 128, MUT, 1.5, 8)
    f.text(140, 116, '取基 B₁', 11, MUT, 'end')
    f.text(462, 116, '取基 B₂', 11, MUT, 'start')
    f.box(40, 132, 170, 46, 'A = [T]_{B₁}', TEA, 'none', 12, TXT)
    f.box(390, 132, 170, 46, 'A′ = [T]_{B₂}', AMB, 'none', 12, TXT)
    f.arrow(214, 155, 386, 155, MUT, 1.6, 9)
    f.text(300, 142, 'A′ = P⁻¹AP', 12.5, TXT, 'middle', '600')
    f.text(300, 198, 'P 是基变换矩阵：把 B₂ 的坐标翻译成 B₁ 的坐标', 11.5, MUT, 'middle')
    f.box(120, 222, 360, 44, '', GRID, 'none')
    f.text(300, 240, '不随基变化的量：行列式、迹、秩、特征值', 12, TXT, 'middle', '600')
    f.text(300, 258, '它们描述的是 T 本身，不是某个矩阵表示', 11, MUT, 'middle')
    f.text(300, 292, '所以「相似矩阵」不是巧合，是同一个变换的不同视角', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：考题通关流水线 ====================
def d_la_pipeline():
    f = Fig()
    f.text(300, 20, '线代题的判断顺序', 13, TXT, 'middle', '600')
    rows = [('看到方程组', '先算秩：r(A) 和 r(A|b) 比一比', ACC),
            ('看到方阵求逆', '先算 det：为零直接不可逆，省掉消元', TEA),
            ('看到"是否可对角化"', '先算特征值重数，再比几何重数', AMB),
            ('看到二次型', '先配方或算顺序主子式，定正定性', ACC)]
    y = 44
    for a, b, col in rows:
        f.box(56, y, 190, 44, a, col, 'none', 12, TXT)
        f.arrow(250, y + 22, 282, y + 22, MUT, 1.3, 7)
        f.text(292, y + 27, b, 11.5, MUT, 'start')
        y += 56
    f.text(300, 290, '共同点：先算一个"便宜的量"，用它砍掉大半可能，再动手算',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 线代：矩阵乘法是复合 ====================
def d_la_matmul():
    f = Fig()
    f.text(300, 20, '矩阵乘法为什么那样定义：它是变换的复合', 13, TXT, 'middle', '600')
    f.box(44, 58, 118, 44, 'x', MUT, 'none', 12, TXT)
    f.arrow(166, 80, 212, 80, TEA, 1.8, 9)
    f.text(189, 66, 'B', 12.5, TEA, 'middle', '600')
    f.box(216, 58, 118, 44, 'Bx', TEA, 'none', 12, TXT)
    f.arrow(338, 80, 384, 80, ACC, 1.8, 9)
    f.text(361, 66, 'A', 12.5, ACC, 'middle', '600')
    f.box(388, 58, 150, 44, 'A(Bx)', ACC, 'none', 12, TXT)
    f.line(103, 110, 103, 134, MUT, 1.2, '4 4')
    f.line(463, 110, 463, 134, MUT, 1.2, '4 4')
    f.arrow(103, 138, 455, 138, AMB, 1.8, 9)
    f.text(279, 126, '一步到位：(AB)x', 12.5, AMB, 'middle', '600')
    f.text(300, 176, '要让两条路结果相同，AB 的定义就只能是「行乘列」那一种', 12, TXT, 'middle', '600')
    f.box(70, 200, 460, 70, '', GRID, 'none')
    f.text(300, 222, '顺序不能换：先 B 后 A 写作 AB，右边的先作用', 11.5, MUT, 'middle')
    f.text(300, 244, 'AB ≠ BA 不是"矩阵很怪"，是"先转再缩"和"先缩再转"本来就不同',
           11.5, MUT, 'middle')
    f.text(300, 262, '而 (AB)C = A(BC) 成立，因为复合本来就满足结合律', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：二次型的三种形状 ====================
def d_la_quad():
    f = Fig()
    import math as _m
    f.text(300, 20, '正定、负定、不定：看等高线就够了', 13, TXT, 'middle', '600')
    cfg = [(44, '正定', '椭圆，中心是最低点', ACC, 1.0, 2.2),
           (225, '负定', '椭圆，中心是最高点', TEA, -1.0, -2.2),
           (406, '不定', '双曲线，中心是鞍点', AMB, 1.0, -2.2)]
    for x0, name, sub, col, a, b in cfg:
        p = Plot(f, x0, 44, 150, 150, (-2.2, 2.2), (-2.2, 2.2))
        p.axes()
        for lev in (0.6, 1.5, 2.8):
            pts = []
            for i in range(241):
                t = -2.1 + i * 4.2 / 240
                if a * b > 0:
                    r = lev
                    pts.append(p.P(_m.sqrt(r / abs(a)) * _m.cos(t * 3),
                                   _m.sqrt(r / abs(b)) * _m.sin(t * 3)))
                else:
                    v = (lev + a * t * t) / (-b)
                    if v < 0 or v > 4.4:
                        if len(pts) > 1:
                            f.path(pts, col, 1.3)
                        pts = []
                        continue
                    pts.append(p.P(t, _m.sqrt(v)))
            if len(pts) > 1:
                f.path(pts, col, 1.3)
            if a * b < 0:
                f.path([(x, 2 * p.Y(0) - y) for x, y in pts], col, 1.3)
        p.dot(0, 0, 3.4, col)
        f.text(x0 + 75, 214, name, 12.5, col, 'middle', '600')
        f.text(x0 + 75, 232, sub, 10.5, MUT, 'middle')
    f.text(300, 262, '判据：全部特征值同号即定号，有正有负就是不定', 11.5, TXT, 'middle', '600')
    f.text(300, 284, '顺序主子式全为正 ⟺ 正定；交错变号 ⟺ 负定', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：维数与子空间 ====================
def d_la_dim():
    f = Fig()
    f.text(300, 20, '四个基本子空间，维数被秩锁死', 13, TXT, 'middle', '600')
    f.text(152, 50, 'Rⁿ（定义域一侧）', 12, TXT, 'middle', '600')
    f.text(452, 50, 'Rᵐ（陪域一侧）', 12, TXT, 'middle', '600')
    f.box(58, 66, 188, 52, '行空间', ACC, 'none', 12, TXT)
    f.text(152, 104, '维数 = r', 11, MUT, 'middle')
    f.box(58, 132, 188, 52, '零空间 N(A)', MUT, 'none', 12, TXT)
    f.text(152, 170, '维数 = n − r', 11, MUT, 'middle')
    f.box(358, 66, 188, 52, '列空间 C(A)', TEA, 'none', 12, TXT)
    f.text(452, 104, '维数 = r', 11, MUT, 'middle')
    f.box(358, 132, 188, 52, '左零空间', MUT, 'none', 12, TXT)
    f.text(452, 170, '维数 = m − r', 11, MUT, 'middle')
    f.arrow(250, 92, 354, 92, AMB, 1.8, 9)
    f.text(302, 80, 'A 一一对应', 11, AMB, 'middle', '600')
    f.arrow(250, 158, 300, 120, MUT, 1.4, 8)
    f.text(306, 150, '全被压成 0', 11, MUT, 'start')
    f.text(300, 216, '秩-零化度定理：dim 行空间 + dim 零空间 = n', 12, TXT, 'middle', '600')
    f.text(300, 240, '行秩 = 列秩 = r，所以左右两个 r 是同一个数', 11.5, MUT, 'middle')
    f.text(300, 266, '一个 3×5 矩阵若秩为 2，零空间一定是 3 维——这是算出来的，不用猜',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 线代：解集 = 特解 + 齐次通解 ====================
def d_la_solset():
    f = Fig()
    f.text(300, 20, '解集是一条平移过的直线，不过原点', 13, TXT, 'middle', '600')
    p = Plot(f, 80, 44, 440, 206, (-2.4, 3.6), (-1.6, 2.8))
    p.axes('x₁', 'x₂')
    p.curve(lambda x: 0.55 * x, -2.3, 3.5, MUT, 1.8, dash='6 4')
    p.curve(lambda x: 0.55 * x + 1.1, -2.3, 3.5, ACC, 2.3)
    f.text(p.X(3.3), p.Y(0.55 * 3.3) + 16, 'Ax=0 的解：过原点', 11, MUT, 'end', '600')
    f.text(p.X(-0.1), p.Y(0.55 * (-0.1) + 1.1) - 10, 'Ax=b 的解：平移了', 11, ACC, 'start', '600')
    p.dot(0, 1.1, 3.6, AMB)
    p.label(0, 1.1, '特解 x₀', 11, AMB, 'end', -6, 4)
    p.dot(0, 0, 3.2, MUT)
    p.arrow(0, 1.1, 1.8, 2.09, TEA, 1.8, 8)
    f.text(p.X(1.9), p.Y(2.09) - 6, '沿齐次解方向滑动', 11, TEA, 'start')
    f.text(300, 278, 'x = x₀ + k·ξ：换一个特解只是换个起点，整条直线不变',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 线代：线性相关就是共线共面 ====================
def d_la_dep():
    f = Fig()
    f.text(300, 20, '线性相关 = 有人是多余的', 13, TXT, 'middle', '600')
    p1 = Plot(f, 58, 46, 200, 180, (-0.5, 3.2), (-0.5, 3.2))
    p1.axes('', '')
    p1.arrow(0, 0, 2.4, 0.9, ACC, 2.2, 9)
    p1.arrow(0, 0, 0.8, 2.6, TEA, 2.2, 9)
    p1.label(2.4, 0.9, 'a₁', 11.5, ACC, 'start', 5, 4)
    p1.label(0.8, 2.6, 'a₂', 11.5, TEA, 'start', 5, -2)
    f.text(158, 248, '无关：张成整个平面', 12, TXT, 'middle', '600')
    f.text(158, 266, '去掉任何一个都少一维', 11, MUT, 'middle')
    p2 = Plot(f, 342, 46, 200, 180, (-0.5, 3.2), (-0.5, 3.2))
    p2.axes('', '')
    p2.arrow(0, 0, 1.2, 0.45, ACC, 2.2, 9)
    p2.arrow(0, 0, 2.7, 1.0125, TEA, 1.8, 9)
    p2.label(1.2, 0.45, 'a₁', 11.5, ACC, 'middle', -4, 16)
    p2.label(2.7, 1.0125, 'a₂ = 2.25 a₁', 11.5, TEA, 'start', 4, -6)
    f.text(442, 248, '相关：只张成一条直线', 12, AMB, 'middle', '600')
    f.text(442, 266, '去掉 a₂ 什么也没少', 11, MUT, 'middle')
    f.text(300, 298, '判定就是解 k₁a₁+k₂a₂=0：只有全零解才无关，有非零解就相关',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：DFA 状态转移 ====================
def d_ds_dfa():
    f = Fig()
    f.text(300, 20, '接受「含偶数个 1」的 DFA', 13, TXT, 'middle', '600')
    cx = [180, 420]
    cy = 120
    for i, (x, lab, acc) in enumerate(((180, 'q₀', True), (420, 'q₁', False))):
        f.add((x - 36, cy - 36, x + 36, cy + 36),
              '<circle cx="%s" cy="%s" r="34" fill="none" stroke="%s" stroke-width="1.8"/>'
              % (n(x), n(cy), ACC if acc else STRONG))
        if acc:
            f.add((x - 40, cy - 40, x + 40, cy + 40),
                  '<circle cx="%s" cy="%s" r="39" fill="none" stroke="%s" stroke-width="1.5"/>' % (n(x), n(cy), ACC))
        f.text(x, cy + 5, lab, 14, ACC if acc else TXT, 'middle', '600')
    f.arrow(72, 120, 136, 120, MUT, 1.8, 9)
    f.text(68, 110, '起始', 11, MUT, 'end')
    f.add((144, 48, 456, 96),
          '<path d="M 206 100 Q 300 44 394 100" fill="none" stroke="%s" stroke-width="1.7"/>' % TEA)
    f.head(394, 100, 58, TEA, 8)
    f.text(300, 50, '读到 1', 11.5, TEA, 'middle', '600')
    f.add((144, 144, 456, 192),
          '<path d="M 394 140 Q 300 196 206 140" fill="none" stroke="%s" stroke-width="1.7"/>' % TEA)
    f.head(206, 140, 238, TEA, 8)
    f.text(300, 190, '读到 1', 11.5, TEA, 'middle', '600')
    f.add((126, 68, 180, 122),
          '<path d="M 156 92 A 22 22 0 1 1 152 124" fill="none" stroke="%s" stroke-width="1.5"/>' % MUT)
    f.head(152, 124, 100, MUT, 7)
    f.text(118, 78, '读到 0', 11, MUT, 'end')
    f.add((420, 68, 476, 122),
          '<path d="M 444 92 A 22 22 0 1 0 448 124" fill="none" stroke="%s" stroke-width="1.5"/>' % MUT)
    f.head(448, 124, 80, MUT, 7)
    f.text(482, 78, '读到 0', 11, MUT, 'start')
    f.text(180, 236, '接受态：1 的个数为偶', 11, ACC, 'middle')
    f.text(420, 236, '非接受态：1 的个数为奇', 11, MUT, 'middle')
    f.text(300, 268, '有限状态只记得住「奇偶」这一位，记不住「数了多少个」', 11.5, MUT, 'middle')
    f.text(300, 290, '这正是 0ⁿ1ⁿ 不是正则语言的原因', 11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 离散：离散数学的四块地图 ====================
def d_ds_map():
    f = Fig()
    f.text(300, 20, '四块内容，都在回答「有限对象怎么数、怎么连、怎么证」', 13, TXT, 'middle', '600')
    cfg = [('逻辑与证明', '命题 · 量词 · 证明方法', '回答「这句话对不对」', ACC),
           ('集合与关系', '集合 · 关系 · 函数 · 等价类', '回答「怎么把对象分组」', TEA),
           ('图论与树', '连通 · 路径 · 匹配 · 流', '回答「谁和谁连着」', AMB),
           ('计数与递推', '排列组合 · 递推 · 生成函数', '回答「一共有多少个」', ACC)]
    y = 48
    for a, b, c, col in cfg:
        f.box(50, y, 150, 50, a, col, 'none', 12.5, TXT)
        f.text(214, y + 22, b, 11.5, TXT, 'start')
        f.text(214, y + 40, c, 11, MUT, 'start')
        y += 62
    f.text(300, 312, '它们之间互相调用：证明用到计数，计数用到递推，递推常画成图',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：四种计数模型 ====================
def d_ds_count():
    f = Fig()
    f.text(300, 20, '从 n 个里取 k 个：两个问题决定用哪条公式', 13, TXT, 'middle', '600')
    f.text(178, 58, '顺序重要？', 12.5, TXT, 'middle', '600')
    f.text(428, 58, '能重复取？', 12.5, TXT, 'middle', '600')
    cells = [('排列 Aⁿₖ', 'n!/(n−k)!', '是', '否', ACC),
             ('重复排列 nᵏ', 'nᵏ', '是', '是', TEA),
             ('组合 Cⁿₖ', 'n!/(k!(n−k)!)', '否', '否', AMB),
             ('重复组合', 'C(n+k−1, k)', '否', '是', MUT)]
    y = 78
    for name, formula, ordr, rep, col in cells:
        f.box(46, y, 146, 44, name, col, 'none', 12, TXT)
        f.text(208, y + 27, formula, 12, TXT, 'start', '600')
        f.text(372, y + 27, ordr, 12, col, 'middle', '600')
        f.text(470, y + 27, rep, 12, col, 'middle', '600')
        y += 54
    f.text(372, 70, '顺序', 11, MUT, 'middle')
    f.text(470, 70, '重复', 11, MUT, 'middle')
    f.text(300, 316, '例：从 5 本书取 3 本摆在书架 → 顺序重要、不重复 → A⁵₃ = 60',
           11.5, MUT, 'middle')
    f.text(300, 338, '例：从 5 种糖果买 3 颗 → 顺序不重要、可重复 → C(7,3) = 35',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：生成函数把选择变成乘法 ====================
def d_ds_genfun():
    f = Fig()
    f.text(300, 20, '每个物品一个多项式，乘起来就是全部方案', 13, TXT, 'middle', '600')
    items = [('1 元硬币', '任意多枚', '1 + x + x² + x³ + …', ACC),
             ('2 元硬币', '任意多枚', '1 + x² + x⁴ + x⁶ + …', TEA),
             ('5 元硬币', '最多一枚', '1 + x⁵', AMB)]
    y = 50
    for a, b, g, col in items:
        f.box(44, y, 140, 46, a, col, 'none', 12, TXT)
        f.text(196, y + 20, b, 11, MUT, 'start')
        f.text(196, y + 38, g, 12, col, 'start', '600')
        y += 56
    f.line(44, 222, 556, 222, STRONG, 1.4)
    f.text(300, 246, '三式相乘，xⁿ 的系数就是「凑出 n 元」的方案数', 12.5, TXT, 'middle', '600')
    f.text(300, 272, '凑 6 元：展开后 x⁶ 的系数是 5', 12, AMB, 'middle', '600')
    f.text(300, 294, '1×6 · 1×4+2 · 1×2+2×2 · 2×3 · 1+5', 11.5, MUT, 'middle')
    f.text(300, 324, '「约束」直接写进每个因子里——这是生成函数最省事的地方', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：度数与握手定理 ====================
def d_ds_degree():
    f = Fig()
    import math as _m
    f.text(300, 20, '所有点的度数加起来，正好是边数的两倍', 13, TXT, 'middle', '600')
    pos = {'A': (170, 80), 'B': (300, 62), 'C': (430, 92), 'D': (400, 200), 'E': (210, 198)}
    edges = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E'), ('E', 'A'), ('A', 'C'), ('B', 'E')]
    for u, v in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        f.line(x1, y1, x2, y2, STRONG, 1.5)
    deg = {k: 0 for k in pos}
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    for k, (x, y) in pos.items():
        f.add((x - 17, y - 17, x + 17, y + 17),
              '<circle cx="%s" cy="%s" r="16" fill="var(--bg)" stroke="%s" stroke-width="1.8"/>' % (n(x), n(y), ACC))
        f.text(x, y + 5, k, 12.5, ACC, 'middle', '600')
        f.text(x, y - 24, 'deg %d' % deg[k], 10.5, MUT, 'middle')
    f.text(300, 248, '度数和 = 3+3+3+2+3 = 14 = 2 × 7 条边  ✓', 12.5, TXT, 'middle', '600')
    f.text(300, 274, '推论：度数为奇的顶点必定成双出现，这里是 A B C E 四个', 11.5, MUT, 'middle')
    f.text(300, 296, '每条边给两端各加 1，所以总和一定是偶数', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：真值表到电路 ====================
def d_ds_logic():
    f = Fig()
    f.text(300, 20, '真值表 → 主析取范式 → 电路，是机械的三步', 13, TXT, 'middle', '600')
    hdr = ['p', 'q', 'p→q']
    rows = [('0', '0', '1'), ('0', '1', '1'), ('1', '0', '0'), ('1', '1', '1')]
    x0, y0 = 52, 54
    for j, h in enumerate(hdr):
        f.text(x0 + 30 + j * 56, y0 + 16, h, 12, TXT, 'middle', '600')
    for i, r in enumerate(rows):
        yy = y0 + 28 + i * 30
        mark = r[2] == '1'
        if mark:
            f.add((x0, yy, x0 + 170, yy + 26),
                  '<rect x="%s" y="%s" width="170" height="26" rx="4" fill="%s" opacity="0.12" stroke="none"/>'
                  % (n(x0), n(yy), ACC))
        for j, v in enumerate(r):
            f.text(x0 + 30 + j * 56, yy + 18, v, 12, ACC if mark else MUT, 'middle')
    f.text(x0 + 85, y0 + 166, '取结果为 1 的三行', 11, ACC, 'middle', '600')
    f.arrow(240, 128, 290, 128, MUT, 1.6, 9)
    f.text(300, 76, '每行写一个小项：', 11.5, TXT, 'start', '600')
    f.text(300, 100, '¬p∧¬q', 12, ACC, 'start')
    f.text(300, 122, '¬p∧q', 12, ACC, 'start')
    f.text(300, 144, 'p∧q', 12, ACC, 'start')
    f.text(300, 176, '或起来：', 11.5, TXT, 'start', '600')
    f.text(300, 198, '(¬p∧¬q) ∨ (¬p∧q) ∨ (p∧q)', 12, TEA, 'start', '600')
    f.text(300, 222, '化简后 = ¬p ∨ q', 12.5, AMB, 'start', '600')
    f.text(300, 262, '这正是「蕴含」的等值式', 11.5, MUT, 'start')
    f.text(300, 294, '任何真值表都能这样还原成公式——所以「与或非」是功能完备的',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：题型判断入口 ====================
def d_ds_route():
    f = Fig()
    f.text(300, 20, '离散题的分流：先认对象，再选工具', 13, TXT, 'middle', '600')
    rows = [('出现「所有 / 存在」', '翻成量词，注意否定要换量词', ACC),
            ('出现「有多少种」', '先判顺序和重复，再套计数公式', TEA),
            ('出现「能否连通 / 最短」', '画成图，数度数或跑 BFS', AMB),
            ('出现「第 n 项」', '写递推，再解特征方程或用生成函数', ACC),
            ('出现「证明不可能」', '反证、抽屉、不变量，三选一', TEA)]
    y = 46
    for a, b, col in rows:
        f.box(48, y, 192, 42, a, col, 'none', 11.5, TXT)
        f.arrow(244, y + 21, 274, y + 21, MUT, 1.3, 7)
        f.text(284, y + 26, b, 11.5, MUT, 'start')
        y += 52
    f.text(300, 326, '最后一行最常被忘：「证明做不到」几乎总是找一个不变量',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 离散：最大流最小割 ====================
def d_ds_flow():
    f = Fig()
    f.text(300, 20, '最大流 = 最小割：瓶颈在哪，上限就在哪', 13, TXT, 'middle', '600')
    pos = {'s': (70, 140), 'a': (210, 72), 'b': (210, 208), 'c': (380, 72), 'd': (380, 208), 't': (520, 140)}
    edges = [('s', 'a', 10), ('s', 'b', 8), ('a', 'c', 6), ('a', 'd', 4),
             ('b', 'd', 9), ('c', 't', 7), ('d', 't', 5)]
    cut = {('a', 'c'), ('a', 'd'), ('b', 'd')}
    for u, v, c in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        col = AMB if (u, v) in cut else STRONG
        f.arrow(x1, y1, x2, y2, col, 2.0 if (u, v) in cut else 1.4, 8)
        f.text((x1 + x2) / 2, (y1 + y2) / 2 - 7, str(c), 11, col, 'middle', '600')
    for k, (x, y) in pos.items():
        col = ACC if k in 'st' else STRONG
        f.add((x - 18, y - 18, x + 18, y + 18),
              '<circle cx="%s" cy="%s" r="17" fill="var(--bg)" stroke="%s" stroke-width="1.8"/>' % (n(x), n(y), col))
        f.text(x, y + 5, k, 12.5, col, 'middle', '600')
    f.line(290, 36, 290, 248, AMB, 1.6, '7 5')
    f.text(290, 266, '一条割：容量 6+4+9 = 19', 11.5, AMB, 'middle', '600')
    f.text(300, 296, '但出口侧更紧：c→t 与 d→t 合计 7+5 = 12，这才是最小割', 11.5, TXT, 'middle', '600')
    f.text(300, 318, '所以最大流是 12——找瓶颈比一条条增广路地试快得多', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：量词顺序 ====================
def d_ds_quant():
    f = Fig()
    f.text(300, 20, '换一下量词顺序，说的就是两件事', 13, TXT, 'middle', '600')
    f.box(36, 50, 254, 44, '∀x ∃y  P(x, y)', ACC, 'none', 13, TXT)
    f.text(163, 114, '每个 x 都能找到配得上它的 y', 11.5, MUT, 'middle')
    f.text(163, 134, 'y 可以随 x 变', 11.5, ACC, 'middle', '600')
    for i, (xa, yb) in enumerate(((60, 60), (110, 150), (160, 100))):
        f.dot(80 + i * 34, 166, 3.2, ACC)
        f.dot(80 + i * 34 + 10, 206, 3.2, TEA)
        f.arrow(80 + i * 34, 172, 80 + i * 34 + 10, 200, MUT, 1.1, 6)
    f.text(163, 230, '三个 x 配了三个不同的 y', 11, MUT, 'middle')
    f.box(310, 50, 254, 44, '∃y ∀x  P(x, y)', AMB, 'none', 13, TXT)
    f.text(437, 114, '存在一个 y，对所有 x 都好使', 11.5, MUT, 'middle')
    f.text(437, 134, 'y 必须是同一个', 11.5, AMB, 'middle', '600')
    for i in range(3):
        f.dot(390 + i * 34, 166, 3.2, ACC)
        f.arrow(390 + i * 34, 172, 437, 200, MUT, 1.1, 6)
    f.dot(437, 206, 3.4, AMB)
    f.text(437, 230, '三个 x 共用同一个 y', 11, MUT, 'middle')
    f.text(300, 266, '后者比前者强：∃y∀x ⟹ ∀x∃y，反过来不成立', 12, TXT, 'middle', '600')
    f.text(300, 290, '「每个人都有母亲」为真，「有一个人是所有人的母亲」为假', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：三种证明骨架 ====================
def d_ds_proof():
    f = Fig()
    f.text(300, 20, '三种证法，起手式完全不同', 13, TXT, 'middle', '600')
    cfg = [('直接证明', '假设前提 P', '推导', '得出结论 Q', ACC),
           ('反证法', '假设 ¬Q 成立', '推导', '导出矛盾', AMB),
           ('数学归纳', '验 n=1 成立', '设 n=k 成立', '推出 n=k+1', TEA)]
    y = 48
    for name, a, b, c, col in cfg:
        f.text(62, y + 27, name, 12.5, col, 'start', '600')
        f.box(152, y, 118, 44, a, col, 'none', 11, TXT)
        f.arrow(274, y + 22, 300, y + 22, MUT, 1.3, 7)
        f.box(304, y, 90, 44, b, MUT, 'none', 11, TXT)
        f.arrow(398, y + 22, 424, y + 22, MUT, 1.3, 7)
        f.box(428, y, 126, 44, c, col, 'none', 11, TXT)
        y += 62
    f.text(300, 252, '反证法适合「不存在 / 无理数 / 无穷多」这类否定性命题',
           11.5, TXT, 'middle', '600')
    f.text(300, 276, '归纳法适合带自然数参数的命题，但必须验基础步——跳过它能"证明"任何错话',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：递推的展开树 ====================
def d_ds_recur():
    f = Fig()
    f.text(300, 20, 'T(n) = 2T(n/2) + n 的展开树', 13, TXT, 'middle', '600')
    levels = [(1, 'n', 'n'), (2, 'n/2', 'n'), (4, 'n/4', 'n')]
    y = 54
    for cnt, size, total in levels:
        w = 420.0 / cnt - 10
        for i in range(cnt):
            x = 90 + i * (420.0 / cnt)
            f.box(x, y, w, 36, size, ACC, 'none', 11.5, TXT)
        f.text(538, y + 23, '合计 ' + total, 11.5, AMB, 'start', '600')
        y += 54
    f.text(300, y + 2, '⋯⋯  共 log₂n 层  ⋯⋯', 12, MUT, 'middle')
    f.text(538, y + 2, '每层都是 n', 11.5, AMB, 'start', '600')
    f.line(80, y + 22, 600, y + 22, STRONG, 1.4)
    f.text(300, y + 46, 'T(n) = n × log₂n = Θ(n log n)', 13, TXT, 'middle', '600')
    f.text(300, y + 72, '归并排序正是这个式子；换成 2T(n/2)+1 则每层减半，结果是 Θ(n)',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：等价关系就是划分 ====================
def d_ds_equiv():
    f = Fig()
    f.text(300, 20, '等价关系与划分是同一件事的两种说法', 13, TXT, 'middle', '600')
    f.add((40, 46, 268, 250),
          '<rect x="44" y="52" width="220" height="192" rx="14" fill="none" stroke="%s" stroke-width="1.5"/>' % STRONG)
    f.text(154, 44, '集合 S = {0,1,…,8}', 11.5, MUT, 'middle')
    groups = [('[0] = {0,3,6}', ACC, 76), ('[1] = {1,4,7}', TEA, 136), ('[2] = {2,5,8}', AMB, 196)]
    for lab, col, yy in groups:
        f.add((60, yy - 18, 252, yy + 22),
              '<rect x="62" y="%s" width="186" height="40" rx="10" fill="%s" opacity="0.12" stroke="%s" stroke-width="1.3"/>'
              % (n(yy - 16), col, col))
        f.text(155, yy + 9, lab, 12, col, 'middle', '600')
    f.text(154, 268, '模 3 同余的三个等价类', 11.5, TXT, 'middle', '600')
    f.text(400, 72, '三条性质各对应一件事', 12.5, TXT, 'middle', '600')
    pairs = [('自反 a~a', '每个元素都在自己的类里'),
             ('对称 a~b⇒b~a', '同类关系不分先后'),
             ('传递 a~b,b~c⇒a~c', '类不会"串门"，所以互不相交')]
    yy = 106
    for a, b in pairs:
        f.text(300, yy, a, 12, ACC, 'start', '600')
        f.text(300, yy + 20, b, 11, MUT, 'start')
        yy += 52
    f.text(300, 290, '缺任何一条，"类"就会重叠或漏掉元素，不再是划分', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：容斥原理 ====================
def d_ds_incl():
    f = Fig()
    f.text(300, 20, '容斥：加多了就减回去', 13, TXT, 'middle', '600')
    cx, cy, r = 246, 150, 76
    f.add((cx - r, cy - r, cx + r + 108, cy + r),
          '<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="0.14" stroke="%s" stroke-width="1.6"/>'
          % (n(cx), n(cy), n(r), ACC, ACC))
    f.add((cx + 108 - r, cy - r, cx + 108 + r, cy + r),
          '<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="0.14" stroke="%s" stroke-width="1.6"/>'
          % (n(cx + 108), n(cy), n(r), TEA, TEA))
    f.text(cx - 34, cy + 5, '|A| = 30', 12, ACC, 'middle', '600')
    f.text(cx + 142, cy + 5, '|B| = 25', 12, TEA, 'middle', '600')
    f.text(cx + 54, cy + 5, '12', 12.5, AMB, 'middle', '600')
    f.text(cx + 54, cy + 24, '交集', 10.5, AMB, 'middle')
    f.text(300, 252, '直接相加 30 + 25 = 55，但中间那 12 个被数了两遍', 11.5, MUT, 'middle')
    f.text(300, 276, '|A ∪ B| = 30 + 25 − 12 = 43', 13, TXT, 'middle', '600')
    f.text(300, 302, '三个集合时要「加单个 − 加两两 + 加三个」，符号交错', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 离散：树的三种遍历 ====================
def d_ds_tree():
    f = Fig()
    f.text(300, 20, '同一棵树，三种遍历访问顺序不同', 13, TXT, 'middle', '600')
    pos = {'A': (300, 60), 'B': (210, 128), 'C': (390, 128),
           'D': (160, 196), 'E': (260, 196), 'F': (440, 196)}
    edges = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'), ('C', 'F')]
    for u, v in edges:
        f.line(pos[u][0], pos[u][1] + 16, pos[v][0], pos[v][1] - 16, STRONG, 1.5)
    for k, (x, y) in pos.items():
        f.add((x - 17, y - 17, x + 17, y + 17),
              '<circle cx="%s" cy="%s" r="16" fill="var(--bg)" stroke="%s" stroke-width="1.8"/>' % (n(x), n(y), ACC))
        f.text(x, y + 5, k, 12.5, ACC, 'middle', '600')
    rows = [('前序（根左右）', 'A B D E C F', '复制一棵树', ACC),
            ('中序（左根右）', 'D B E A C F', '二叉搜索树得到有序序列', TEA),
            ('后序（左右根）', 'D E B F C A', '释放内存、算表达式值', AMB)]
    y = 238
    for a, b, c, col in rows:
        f.text(76, y, a, 11.5, col, 'start', '600')
        f.text(228, y, b, 12, TXT, 'start', '600')
        f.text(350, y, c, 11, MUT, 'start')
        y += 26
    f.text(300, 336, '三者只差「根在什么时候访问」，左右子树的先后始终不变',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：从频率到概率 ====================
def d_pr_freq():
    f = Fig()
    import random as _r
    f.text(300, 20, '抛硬币 1000 次，频率怎么稳定到 0.5', 13, TXT, 'middle', '600')
    p = Plot(f, 66, 40, 466, 206, (0, 1000), (0.1, 0.9))
    y0, x0 = p.axes('抛掷次数', '正面频率')
    p.hline(0.5, AMB, '6 4', 1.5)
    f.text(p.X(980), p.Y(0.5) - 8, '理论值 0.5', 11, AMB, 'end', '600')
    _r.seed(7)
    for col, w in ((MUT, 1.2), (TEA, 1.2), (ACC, 1.9)):
        head = 0
        pts = []
        for i in range(1, 1001):
            head += 1 if _r.random() < 0.5 else 0
            if i >= 5:
                pts.append(p.P(i, head / float(i)))
        f.path(pts, col, w)
    p.band(0, 0.45, 1000, 0.55, ACC, 0.07)
    f.text(p.X(620), p.Y(0.8), '前几十次抖得厉害', 11, MUT, 'middle')
    f.text(p.X(700), p.Y(0.6), '几百次之后收进窄带', 11, ACC, 'middle', '600')
    f.text(300, 272, '三条独立的试验，最后都进了同一条带——这就是大数定律在说的事',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：条件期望是分段取平均 ====================
def d_pr_condexp():
    f = Fig()
    f.text(300, 20, 'E(Y|X) 是一个随 X 变化的量，不是一个数', 13, TXT, 'middle', '600')
    p = Plot(f, 66, 42, 466, 200, (0, 6), (0, 6))
    p.axes('X', 'Y')
    import random as _r
    _r.seed(3)
    for i in range(110):
        x = _r.uniform(0.2, 5.8)
        y = 0.75 * x + 1.0 + _r.gauss(0, 0.75)
        if 0.1 < y < 5.9:
            p.dot(x, y, 2.0, MUT)
    for k in range(5):
        xa, xb = 0.3 + k * 1.1, 0.3 + (k + 1) * 1.1
        m = 0.75 * (xa + xb) / 2 + 1.0
        p.seg(xa, m, xb, m, AMB, 2.4)
        p.vline(xb, GRID, '3 3', 0.9)
    p.curve(lambda x: 0.75 * x + 1.0, 0.3, 5.8, ACC, 1.6, dash='6 4')
    f.text(p.X(4.6), p.Y(5.3), '每一竖条内取平均', 11.5, AMB, 'middle', '600')
    f.text(p.X(4.3), p.Y(1.0), '连起来就是 E(Y|X)', 11.5, ACC, 'middle', '600')
    f.text(300, 268, '全期望公式：把各条的平均按各条的概率再平均一次，就回到 E(Y)',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：贝叶斯的面积图 ====================
def d_pr_bayes():
    f = Fig()
    f.text(300, 20, '把人群画成方块，贝叶斯就是在数面积', 13, TXT, 'middle', '600')
    X, Y, W, H = 60, 46, 300, 210
    f.add((X, Y, X + W, Y + H),
          '<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="1.5"/>'
          % (n(X), n(Y), n(W), n(H), STRONG))
    bw = W * 0.01 * 6
    f.add((X, Y, X + bw, Y + H),
          '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="0.18" stroke="none"/>'
          % (n(X), n(Y), n(bw), n(H), ACC))
    f.add((X, Y, X + bw, Y + H * 0.99),
          '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="0.55" stroke="none"/>'
          % (n(X), n(Y), n(bw), n(H * 0.99), ACC))
    f.add((X + bw, Y, X + W, Y + H * 0.05),
          '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="0.55" stroke="none"/>'
          % (n(X + bw), n(Y), n(W - bw), n(H * 0.05), AMB))
    f.text(X + bw / 2, Y + H + 18, '患病 1%', 11, ACC, 'middle', '600')
    f.text(X + (W + bw) / 2, Y + H + 18, '健康 99%', 11, MUT, 'middle', '600')
    f.text(X + W + 14, Y + 8, '阳性', 11.5, AMB, 'start', '600')
    f.text(390, 70, '1000 人里：', 12.5, TXT, 'start', '600')
    rows = [('真阳性', '10 × 99% ≈ 9.9 人', ACC),
            ('假阳性', '990 × 5% ≈ 49.5 人', AMB),
            ('阳性合计', '约 59.4 人', TXT)]
    yy = 98
    for a, b, col in rows:
        f.text(390, yy, a, 11.5, col, 'start', '600')
        f.text(474, yy, b, 11.5, MUT, 'start')
        yy += 26
    f.text(390, 186, 'P(患病 | 阳性)', 12, TXT, 'start', '600')
    f.text(390, 208, '= 9.9 / 59.4 ≈ 17%', 13, ACC, 'start', '600')
    f.text(300, 292, '基础患病率只有 1% 时，假阳性的人数压倒真阳性——这是直觉最容易错的地方',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：四个常见离散分布 ====================
def d_pr_discrete():
    f = Fig()
    import math as _m
    f.text(300, 20, '四个分布，看形状就能对上场景', 13, TXT, 'middle', '600')
    def bars(x0, vals, col, title, sub):
        p = Plot(f, x0, 44, 126, 120, (-0.6, len(vals) - 0.4), (0, max(vals) * 1.18))
        p.axes()
        w = 126.0 / (len(vals) + 1) * 0.62
        for i, v in enumerate(vals):
            xx = p.X(i) - w / 2
            yy = p.Y(v)
            f.add((xx, yy, xx + w, p.Y(0)),
                  '<rect x="%s" y="%s" width="%s" height="%s" rx="2" fill="%s" opacity="0.6" stroke="none"/>'
                  % (n(xx), n(yy), n(w), n(p.Y(0) - yy), col))
        f.text(x0 + 63, 186, title, 12, col, 'middle', '600')
        f.text(x0 + 63, 204, sub, 10.5, MUT, 'middle')
    bars(42, [0.4, 0.6], ACC, '两点分布', '一次试验，成功或失败')
    bars(186, [_m.comb(6, k) * 0.5 ** 6 for k in range(7)], TEA, '二项分布', '固定 n 次，数成功几次')
    bars(330, [0.5 ** (k + 1) for k in range(6)], AMB, '几何分布', '一直试，数第几次成功')
    bars(474, [_m.exp(-2) * 2 ** k / _m.factorial(k) for k in range(7)], ACC, '泊松分布', '单位时间内事件数')
    f.text(300, 236, '二项的 n 很大、p 很小时趋近泊松：λ = np', 12, TXT, 'middle', '600')
    f.text(300, 258, 'n=1000, p=0.002 时，二项与泊松(2) 的各项概率差不到千分之一',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：事件关系的三种图 ====================
def d_pr_event():
    f = Fig()
    f.text(300, 20, '互斥、独立、包含：三件不同的事', 13, TXT, 'middle', '600')
    y = 136
    # 互斥
    f.add((40, 70, 210, 206),
          '<rect x="40" y="70" width="170" height="130" rx="10" fill="none" stroke="%s" stroke-width="1.3"/>' % GRID)
    f.add((62, 96, 122, 176),
          '<circle cx="92" cy="136" r="34" fill="%s" opacity="0.18" stroke="%s" stroke-width="1.5"/>' % (ACC, ACC))
    f.add((128, 96, 188, 176),
          '<circle cx="158" cy="136" r="34" fill="%s" opacity="0.18" stroke="%s" stroke-width="1.5"/>' % (TEA, TEA))
    f.text(92, 141, 'A', 12.5, ACC, 'middle', '600')
    f.text(158, 141, 'B', 12.5, TEA, 'middle', '600')
    f.text(125, 220, '互斥：不相交', 12, TXT, 'middle', '600')
    f.text(125, 240, 'P(AB) = 0', 11.5, MUT, 'middle')
    f.text(125, 258, '一个发生另一个就不会', 11, MUT, 'middle')
    # 独立
    f.add((218, 70, 388, 206),
          '<rect x="218" y="70" width="170" height="130" rx="10" fill="none" stroke="%s" stroke-width="1.3"/>' % GRID)
    f.add((236, 96, 316, 176),
          '<circle cx="276" cy="136" r="38" fill="%s" opacity="0.18" stroke="%s" stroke-width="1.5"/>' % (ACC, ACC))
    f.add((288, 96, 368, 176),
          '<circle cx="328" cy="136" r="38" fill="%s" opacity="0.18" stroke="%s" stroke-width="1.5"/>' % (TEA, TEA))
    f.text(258, 141, 'A', 12.5, ACC, 'middle', '600')
    f.text(348, 141, 'B', 12.5, TEA, 'middle', '600')
    f.text(303, 141, '∩', 11, AMB, 'middle', '600')
    f.text(303, 220, '独立：有交', 12, TXT, 'middle', '600')
    f.text(303, 240, 'P(AB) = P(A)P(B)', 11.5, MUT, 'middle')
    f.text(303, 258, '知道一个不改变另一个', 11, MUT, 'middle')
    # 包含
    f.add((396, 70, 566, 206),
          '<rect x="396" y="70" width="170" height="130" rx="10" fill="none" stroke="%s" stroke-width="1.3"/>' % GRID)
    f.add((436, 88, 532, 184),
          '<circle cx="484" cy="136" r="46" fill="%s" opacity="0.14" stroke="%s" stroke-width="1.5"/>' % (TEA, TEA))
    f.add((448, 112, 496, 160),
          '<circle cx="472" cy="136" r="23" fill="%s" opacity="0.22" stroke="%s" stroke-width="1.5"/>' % (ACC, ACC))
    f.text(472, 141, 'A', 12, ACC, 'middle', '600')
    f.text(522, 112, 'B', 12.5, TEA, 'middle', '600')
    f.text(481, 220, '包含：A ⊂ B', 12, TXT, 'middle', '600')
    f.text(481, 240, 'P(AB) = P(A)', 11.5, MUT, 'middle')
    f.text(481, 258, 'A 发生则 B 必发生', 11, MUT, 'middle')
    f.text(300, 290, '互斥和独立是两回事：互斥（且都非零）恰恰意味着强烈相关',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 概率：期望是重心 ====================
def d_pr_expect():
    f = Fig()
    f.text(300, 20, '期望是分布的重心，方差是离重心的平均偏离', 13, TXT, 'middle', '600')
    vals = [(1, 0.1), (2, 0.2), (3, 0.4), (4, 0.2), (8, 0.1)]
    p = Plot(f, 70, 44, 460, 150, (0, 9), (0, 0.5))
    p.axes('取值', '概率')
    mu = sum(v * q for v, q in vals)
    for v, q in vals:
        xx = p.X(v) - 12
        yy = p.Y(q)
        f.add((xx, yy, xx + 24, p.Y(0)),
              '<rect x="%s" y="%s" width="24" height="%s" rx="3" fill="%s" opacity="0.55" stroke="none"/>'
              % (n(xx), n(yy), n(p.Y(0) - yy), ACC))
        f.text(p.X(v), yy - 7, str(q), 10.5, MUT, 'middle')
    f.line(p.X(0), p.Y(0) + 14, p.X(9), p.Y(0) + 14, STRONG, 2.0)
    f.path([(p.X(mu), p.Y(0) + 16), (p.X(mu) - 11, p.Y(0) + 36), (p.X(mu) + 11, p.Y(0) + 36)],
           AMB, 1.6, fill=AMB, close=True, opacity=0.5)
    f.text(p.X(mu), p.Y(0) + 54, 'E(X) = 3.5', 12.5, AMB, 'middle', '600')
    f.text(300, 262, '0.1×1 + 0.2×2 + 0.4×3 + 0.2×4 + 0.1×8 = 3.5', 11.5, MUT, 'middle')
    f.text(300, 286, '注意那个 8：概率只有 0.1，却把重心从 2.8 拉到了 3.5',
           11.5, TXT, 'middle', '600')
    f.text(300, 308, '尾部的小概率大数值，对期望的影响被普遍低估', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：参数估计与置信区间 ====================
def d_pr_ci():
    f = Fig()
    f.text(300, 20, '置信区间说的是「方法」的可靠性，不是「这一次」的概率', 13, TXT, 'middle', '600')
    import random as _r
    _r.seed(11)
    p = Plot(f, 92, 44, 420, 208, (0.2, 0.8), (0, 21))
    f.line(p.X(0.5), p.Y(0), p.X(0.5), p.Y(21), AMB, 1.8, '6 4')
    f.text(p.X(0.5), p.Y(21) - 8, '真值 0.5', 11.5, AMB, 'middle', '600')
    miss = 0
    for i in range(20):
        c = 0.5 + _r.gauss(0, 0.055)
        half = 0.085
        lo, hi = c - half, c + half
        ok = lo <= 0.5 <= hi
        if not ok:
            miss += 1
        col = ACC if ok else AMB
        yy = p.Y(i + 0.6)
        f.line(p.X(lo), yy, p.X(hi), yy, col, 2.0)
        f.line(p.X(lo), yy - 4, p.X(lo), yy + 4, col, 1.4)
        f.line(p.X(hi), yy - 4, p.X(hi), yy + 4, col, 1.4)
        f.dot(p.X(c), yy, 2.4, col)
    f.text(p.X(0.21), p.Y(10), '20 次抽样', 11, MUT, 'end')
    f.text(300, 276, '20 条区间里有 %d 条没盖住真值——95%% 说的就是这个长期比例' % miss,
           11.5, MUT, 'middle')
    f.text(300, 300, '对已经算出来的某一条区间，真值要么在里面要么不在，没有「95% 的概率」',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 概率：联合、边缘与条件 ====================
def d_pr_joint():
    f = Fig()
    f.text(300, 20, '一张联合分布表，三种读法', 13, TXT, 'middle', '600')
    tbl = [[0.10, 0.20, 0.10], [0.15, 0.30, 0.15]]
    X0, Y0, CW, CH = 120, 56, 86, 42
    f.text(X0 - 16, Y0 - 10, 'Y＼X', 11.5, MUT, 'end', '600')
    for j in range(3):
        f.text(X0 + j * CW + CW / 2, Y0 - 10, 'x%d' % (j + 1), 11.5, TXT, 'middle', '600')
    for i in range(2):
        f.text(X0 - 16, Y0 + i * CH + CH / 2 + 4, 'y%d' % (i + 1), 11.5, TXT, 'end', '600')
        for j in range(3):
            v = tbl[i][j]
            xx, yy = X0 + j * CW, Y0 + i * CH
            f.add((xx, yy, xx + CW, yy + CH),
                  '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="%s" stroke="%s" stroke-width="1"/>'
                  % (n(xx), n(yy), n(CW), n(CH), ACC, n(v * 1.8), GRID))
            f.text(xx + CW / 2, yy + CH / 2 + 4, '%.2f' % v, 12, TXT, 'middle')
    # 边缘
    for j in range(3):
        s = tbl[0][j] + tbl[1][j]
        f.text(X0 + j * CW + CW / 2, Y0 + 2 * CH + 22, '%.2f' % s, 12, TEA, 'middle', '600')
    f.text(X0 - 16, Y0 + 2 * CH + 22, '列和', 11.5, TEA, 'end', '600')
    for i in range(2):
        s = sum(tbl[i])
        f.text(X0 + 3 * CW + 26, Y0 + i * CH + CH / 2 + 4, '%.2f' % s, 12, AMB, 'middle', '600')
    f.text(X0 + 3 * CW + 26, Y0 - 10, '行和', 11.5, AMB, 'middle', '600')
    yy = 190
    f.text(96, yy, '联合：读一个格子', 11.5, TXT, 'start', '600')
    f.text(96, yy + 20, 'P(X=x2, Y=y2) = 0.30', 11.5, MUT, 'start')
    f.text(96, yy + 48, '边缘：把一行或一列加起来', 11.5, TEA, 'start', '600')
    f.text(96, yy + 68, 'P(X=x2) = 0.20 + 0.30 = 0.50', 11.5, MUT, 'start')
    f.text(96, yy + 96, '条件：格子除以那一行（列）的和', 11.5, AMB, 'start', '600')
    f.text(96, yy + 116, 'P(Y=y2 | X=x2) = 0.30 / 0.50 = 0.60', 11.5, MUT, 'start')
    f.text(300, 332, '独立当且仅当每个格子都等于对应的行和乘列和——这里 0.30 ≠ 0.5×0.6 ✗ 不独立',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 概率：考题判断入口 ====================
def d_pr_route():
    f = Fig()
    f.text(300, 20, '概率题的分流：先认清在问哪一层', 13, TXT, 'middle', '600')
    rows = [('问"至少一个"', '算反面：1 − P(一个都没有)', ACC),
            ('给了"已知……"', '条件概率，注意分母换成了条件', TEA),
            ('问"哪个原因更可能"', '贝叶斯，先把先验写出来', AMB),
            ('问平均值 / 波动', '期望与方差，优先用线性性质', ACC),
            ('n 很大问近似', '中心极限定理，化成标准正态', TEA)]
    y = 46
    for a, b, col in rows:
        f.box(48, y, 176, 42, a, col, 'none', 11.5, TXT)
        f.arrow(228, y + 21, 258, y + 21, MUT, 1.3, 7)
        f.text(268, y + 26, b, 11.5, MUT, 'start')
        y += 52
    f.text(300, 326, '第四行的「线性性质」最省事：E(X+Y)=E(X)+E(Y) 不要求独立',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 概率：矩母函数把卷积变乘法 ====================
def d_pr_mgf():
    f = Fig()
    f.text(300, 20, '求和分布：直接卷积很难，变到 MGF 就是相乘', 13, TXT, 'middle', '600')
    f.box(44, 56, 180, 48, 'X 的分布', ACC, 'none', 12, TXT)
    f.box(44, 178, 180, 48, 'X+Y 的分布', ACC, 'none', 12, TXT)
    f.box(376, 56, 180, 48, 'M_X(t)·M_Y(t)', TEA, 'none', 12, TXT)
    f.box(376, 178, 180, 48, 'M_{X+Y}(t)', TEA, 'none', 12, TXT)
    f.arrow(224, 80, 372, 80, MUT, 1.6, 9)
    f.text(298, 68, '取 MGF', 11.5, MUT, 'middle')
    f.arrow(466, 104, 466, 174, TEA, 1.8, 9)
    f.text(478, 142, '直接相乘', 11.5, TEA, 'start', '600')
    f.arrow(372, 202, 228, 202, MUT, 1.6, 9)
    f.text(300, 190, '反查回去', 11.5, MUT, 'middle')
    f.line(134, 104, 134, 174, AMB, 1.8, '6 4')
    f.head(134, 174, 90, AMB, 8)
    f.text(122, 142, '卷积', 11.5, AMB, 'end', '600')
    f.text(122, 160, '很难算', 11, AMB, 'end')
    f.text(300, 256, '绕一圈反而更快——和傅里叶变换把卷积变乘法是同一个思路',
           11.5, TXT, 'middle', '600')
    f.text(300, 280, '例：两个独立泊松 λ₁、λ₂ 相加，MGF 一乘就看出还是泊松(λ₁+λ₂)',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：蒙特卡洛的收敛速度 ====================
def d_pr_mc():
    f = Fig()
    import math as _m
    f.text(300, 20, '误差按 1/√n 下降：精度每加一位，样本要一百倍', 13, TXT, 'middle', '600')
    p = Plot(f, 74, 42, 452, 194, (0, 5), (0, 0.11))
    f.line(p.X(0), p.Y(0), p.X(5), p.Y(0), STRONG, 1.5)
    f.line(p.X(0), p.Y(0), p.X(0), p.Y(0.11), STRONG, 1.5)
    f.head(p.X(5), p.Y(0), 0, STRONG, 7)
    f.head(p.X(0), p.Y(0.11), -90, STRONG, 7)
    p.curve(lambda x: 1.0 / _m.sqrt(10 ** x) if x > 0.05 else None, 0.3, 4.9, ACC, 2.4)
    for k, lab in ((2, '10²'), (3, '10³'), (4, '10⁴')):
        v = 1.0 / _m.sqrt(10 ** k)
        p.dot(k, v, 3.2, AMB)
        p.vline(k, GRID, '3 3', 0.9, 0, v)
        f.text(p.X(k), p.Y(0) + 18, lab, 11, MUT, 'middle')
        f.text(p.X(k) + 8, p.Y(v) - 8, '%.4f' % v, 10.5, AMB, 'start')
    f.text(p.X(2.5), p.Y(0) + 38, '样本数 n', 11.5, MUT, 'middle')
    f.text(p.X(0.2), p.Y(0.105), '误差', 11.5, MUT, 'start')
    f.text(300, 266, '维数完全不出现在这个式子里——这是蒙特卡洛在高维上胜出的唯一原因',
           11.5, TXT, 'middle', '600')
    f.text(300, 290, '网格法在 d 维要 n^d 个点，蒙特卡洛还是 1/√n', 11.5, MUT, 'middle')
    return f.wrap()


# ==================== 概率：分布函数与密度 ====================
def d_pr_cdf():
    f = Fig()
    import math as _m
    f.text(300, 20, '密度下的面积，就是分布函数的高度', 13, TXT, 'middle', '600')
    pdf = lambda x: _m.exp(-x * x / 2) / _m.sqrt(2 * _m.pi)
    p1 = Plot(f, 66, 42, 460, 108, (-3.2, 3.2), (0, 0.46))
    p1.axes('', 'f(x)')
    pts = [p1.P(-3.2, 0)]
    xx = -3.2
    while xx <= 1.0:
        pts.append(p1.P(xx, pdf(xx)))
        xx += 0.05
    pts.append(p1.P(1.0, 0))
    f.path(pts, ACC, 1.0, fill=ACC, close=True, opacity=0.22)
    p1.curve(pdf, -3.2, 3.2, ACC, 2.2)
    p1.vline(1.0, AMB, '4 4', 1.4)
    f.text(p1.X(-0.6), p1.Y(0.12), '面积 ≈ 0.841', 11.5, ACC, 'middle', '600')
    cdf = lambda x: 0.5 * (1 + _m.erf(x / _m.sqrt(2)))
    p2 = Plot(f, 66, 182, 460, 108, (-3.2, 3.2), (0, 1.08))
    p2.axes('x', 'F(x)')
    p2.curve(cdf, -3.2, 3.2, TEA, 2.3)
    p2.vline(1.0, AMB, '4 4', 1.4)
    p2.hline(cdf(1.0), AMB, '4 4', 1.2)
    p2.dot(1.0, cdf(1.0), 3.4, AMB)
    f.text(p2.X(1.25), p2.Y(cdf(1.0)) - 8, 'F(1) = 0.841', 11.5, AMB, 'start', '600')
    f.text(p2.X(2.6), p2.Y(0.25), 'F 单调不减', 11, MUT, 'middle')
    f.text(p2.X(2.6), p2.Y(1.02), '上限是 1', 11, MUT, 'middle')
    f.text(300, 316, 'F 是 f 的积分，f 是 F 的导数——密度本身可以大于 1，分布函数不行',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 概率：变量变换为什么要乘雅可比 ====================
def d_pr_transform():
    f = Fig()
    f.text(300, 20, '换元时密度要乘一个压缩系数', 13, TXT, 'middle', '600')
    p1 = Plot(f, 62, 44, 200, 150, (0, 1.15), (0, 2.4))
    p1.axes('x', 'f(x)')
    p1.curve(lambda x: 1.0, 0.02, 1.0, ACC, 2.3)
    pts = [p1.P(0.3, 0), p1.P(0.3, 1.0), p1.P(0.5, 1.0), p1.P(0.5, 0)]
    f.path(pts, ACC, 1.0, fill=ACC, close=True, opacity=0.25)
    f.text(p1.X(0.4), p1.Y(1.0) - 10, '宽 0.2', 11, ACC, 'middle', '600')
    f.text(p1.X(0.55), p1.Y(2.0), 'X ~ U(0,1)', 11.5, ACC, 'middle', '600')
    f.text(162, 216, '原来：一段宽 0.2 的区间', 11.5, MUT, 'middle')
    f.text(162, 234, '概率 = 0.2 × 1 = 0.2', 11.5, TXT, 'middle', '600')
    f.arrow(276, 118, 326, 118, MUT, 1.8, 9)
    f.text(301, 106, 'Y = X²', 12, TEA, 'middle', '600')
    p2 = Plot(f, 342, 44, 200, 150, (0, 1.15), (0, 2.4))
    p2.axes('y', 'g(y)')
    p2.curve(lambda y: 0.5 / (y ** 0.5) if y > 0.02 else None, 0.05, 1.0, TEA, 2.3)
    import math as _m
    pts2 = [p2.P(0.09, 0)]
    yy = 0.09
    while yy <= 0.25:
        pts2.append(p2.P(yy, 0.5 / _m.sqrt(yy)))
        yy += 0.005
    pts2.append(p2.P(0.25, 0))
    f.path(pts2, TEA, 1.0, fill=TEA, close=True, opacity=0.25)
    f.text(p2.X(0.17), p2.Y(1.85), '宽 0.16', 11, TEA, 'middle', '600')
    f.text(442, 216, '变成：宽 0.16 的区间', 11.5, MUT, 'middle')
    f.text(442, 234, '概率仍是 0.2，所以密度变高了', 11.5, TXT, 'middle', '600')
    f.text(300, 272, '区间被压窄，同样的概率挤进更小的宽度 → 密度必须升高', 11.5, MUT, 'middle')
    f.text(300, 296, 'g(y) = f(x)·|dx/dy|：那个绝对值导数就是压缩倍数', 12, TXT, 'middle', '600')
    return f.wrap()


# ==================== 实作：浮点数不是实数 ====================
def d_ap_float():
    f = Fig()
    f.text(300, 20, '浮点数在数轴上不是均匀分布的', 13, TXT, 'middle', '600')
    y = 86
    f.line(50, y, 550, y, STRONG, 1.6)
    f.head(550, y, 0, STRONG, 7)
    marks = [(0.0, '0'), (0.125, '1'), (0.25, '2'), (0.375, '4'), (0.5, '8'),
             (0.625, '16'), (0.75, '32'), (0.875, '64')]
    for t, lab in marks:
        x = 50 + t * 480
        f.line(x, y - 7, x, y + 7, STRONG, 1.3)
        f.text(x, y + 24, lab, 11, MUT, 'middle')
    for t0, t1, cnt in ((0.125, 0.25, 8), (0.25, 0.375, 8), (0.375, 0.5, 8),
                        (0.5, 0.625, 8), (0.625, 0.75, 8), (0.75, 0.875, 8)):
        for k in range(1, cnt):
            x = 50 + (t0 + (t1 - t0) * k / float(cnt)) * 480
            f.line(x, y - 4, x, y + 4, ACC, 1.0)
    f.text(140, y - 22, '这一段 8 个可表示的数', 11, ACC, 'middle', '600')
    f.text(470, y - 22, '这一段也是 8 个', 11, ACC, 'middle', '600')
    f.text(300, 128, '每个二进制指数区间里数量相同，所以越往右越稀疏', 12, TXT, 'middle', '600')
    f.box(70, 150, 460, 108, '', GRID, 'none')
    f.text(300, 174, '直接后果', 12.5, TXT, 'middle', '600')
    f.text(300, 198, '0.1 + 0.2 ≠ 0.3，因为 0.1 和 0.2 都不能精确表示', 11.5, MUT, 'middle')
    f.text(300, 220, '大数加小数会把小数整个吃掉：1e16 + 1 == 1e16', 11.5, MUT, 'middle')
    f.text(300, 242, '浮点加法不满足结合律，求和次序会改变结果', 11.5, MUT, 'middle')
    f.text(300, 284, '所以判等要用容差，求和要从小到大加（或用 Kahan 补偿）',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 实作：复习的遗忘曲线 ====================
def d_ap_review():
    f = Fig()
    import math as _m
    f.text(300, 20, '每次复习，遗忘曲线都变得更平', 13, TXT, 'middle', '600')
    p = Plot(f, 66, 42, 466, 196, (0, 32), (0, 1.1))
    p.axes('天', '记得住的比例')
    reviews = [0, 1, 3, 7, 14]
    decays = [1.4, 3.2, 7.0, 14.0, 28.0]
    prev = 0
    for i, (t0, k) in enumerate(zip(reviews, decays)):
        t1 = reviews[i + 1] if i + 1 < len(reviews) else 31.5
        pts = []
        t = t0
        while t <= t1:
            pts.append(p.P(t, _m.exp(-(t - t0) / k)))
            t += 0.25
        f.path(pts, ACC if i else MUT, 2.2 if i else 1.8)
        if i:
            p.seg(t0, _m.exp(-(t0 - reviews[i - 1]) / decays[i - 1]), t0, 1.0, AMB, 1.4, '4 3')
            p.dot(t0, 1.0, 3.0, AMB)
            f.text(p.X(t0), p.Y(1.06), 'D+%d' % t0, 10.5, AMB, 'middle', '600')
    p.hline(0.5, GRID, '4 4', 1.0)
    f.text(p.X(31), p.Y(0.54), '一半', 10.5, MUT, 'end')
    f.text(p.X(2.2), p.Y(0.2), '第一次', 11, MUT, 'middle')
    f.text(p.X(2.2), p.Y(0.1), '一天半就忘一半', 10.5, MUT, 'middle')
    f.text(p.X(24), p.Y(0.72), '最后一次：四周才掉一半', 11, ACC, 'middle', '600')
    f.text(300, 266, '1 / 3 / 7 / 14 / 30 天这组间隔，正是沿着曲线"快掉完时再推一把"',
           11.5, MUT, 'middle')
    f.text(300, 290, '关键不是复习次数多，而是每次都卡在快忘的那个点上', 11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 实作：建模五步闭环 ====================
def d_ap_model():
    f = Fig()
    f.text(300, 20, '建模是个闭环，不是一条直线', 13, TXT, 'middle', '600')
    cx, cy, R = 300, 162, 104
    import math as _m
    steps = [('① 提出问题', '把现实问题说成数学问题'),
             ('② 做假设', '明确忽略了什么'),
             ('③ 建立模型', '写出方程或算法'),
             ('④ 求解', '解析解或数值解'),
             ('⑤ 检验', '和数据对，不对就回到 ②')]
    pos = []
    for i in range(5):
        a = -_m.pi / 2 + i * 2 * _m.pi / 5
        pos.append((cx + R * _m.cos(a) * 1.9, cy + R * _m.sin(a) * 0.92))
    for i in range(5):
        x1, y1 = pos[i]
        x2, y2 = pos[(i + 1) % 5]
        col = AMB if i == 4 else MUT
        dx, dy = x2 - x1, y2 - y1
        L = _m.hypot(dx, dy)
        f.arrow(x1 + dx / L * 56, y1 + dy / L * 26, x2 - dx / L * 56, y2 - dy / L * 26, col, 1.5, 8)
    for i, (x, y) in enumerate(pos):
        a, b = steps[i]
        col = (ACC, TEA, ACC, TEA, AMB)[i]
        f.box(x - 72, y - 22, 144, 44, '', col, 'none')
        f.text(x, y - 3, a, 11.5, col, 'middle', '600')
        f.text(x, y + 14, b, 9.5, MUT, 'middle')
    f.text(300, 282, '⑤ 到 ② 那条回边才是建模的核心——第一版模型几乎一定不对',
           11.5, TXT, 'middle', '600')
    f.text(300, 304, '报告里最该写的不是"模型多精巧"，而是"假设是什么、什么时候失效"',
           11.5, MUT, 'middle')
    return f.wrap()


# ==================== 实作：一个证明的骨架 ====================
def d_ap_writing():
    f = Fig()
    f.text(300, 20, '一份能得分的证明长什么样', 13, TXT, 'middle', '600')
    rows = [('已知 / 设', '把条件逐条写出，给每个对象一个符号', ACC),
            ('要证', '把结论也写成符号，别只写"显然"', TEA),
            ('思路一句话', '告诉读者你要干什么，比如"对 n 归纳"', AMB),
            ('主体推导', '每一步注明依据：由哪条定理、哪个假设', ACC),
            ('结论', '回到"要证"的那句话，明确收尾', TEA)]
    y = 44
    for a, b, col in rows:
        f.box(54, y, 118, 44, a, col, 'none', 12, TXT)
        f.text(186, y + 28, b, 11.5, MUT, 'start')
        if y < 240:
            f.arrow(113, y + 44, 113, y + 54, MUT, 1.2, 6)
        y += 54
    f.text(300, 324, '阅卷扣分最多的不是算错，是"跳步"——第四行每步写出依据能挡掉大半',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== AI：论文里的数学该查哪一页 ====================
def d_ai_route():
    f = Fig()
    f.text(300, 20, '论文里卡住的地方，通常只有四类', 13, TXT, 'middle', '600')
    rows = [('看到 ‖·‖、cos、内积', '向量与相似度', '范数、投影、夹角', ACC),
            ('看到 ∇、∂L/∂θ、链式', '梯度与反向传播', '偏导、链式法则', TEA),
            ('看到 log p、KL、CE', '极大似然与交叉熵', '对数、期望、凸性', AMB),
            ('看到 softmax、采样、温度', '概率分布与采样', '分布、归一化、方差', ACC)]
    y = 46
    for a, b, c, col in rows:
        f.box(44, y, 188, 46, a, col, 'none', 11, TXT)
        f.arrow(236, y + 23, 264, y + 23, MUT, 1.3, 7)
        f.text(274, y + 19, b, 11.5, col, 'start', '600')
        f.text(274, y + 37, '需要的基础：' + c, 10.5, MUT, 'start')
        y += 58
    f.text(300, 300, '读论文卡住时先判是哪一类，再回来补那一节，比从头重学快得多',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== AI：交叉熵与 KL ====================
def d_ai_ce():
    f = Fig()
    import math as _m
    f.text(300, 20, '交叉熵：预测越偏，惩罚涨得越快', 13, TXT, 'middle', '600')
    p = Plot(f, 72, 42, 450, 198, (0.02, 1.0), (0, 4.2))
    p.axes('模型给正确类的概率 p', '损失 −log p')
    p.curve(lambda x: -_m.log(x) if x > 0.02 else None, 0.025, 1.0, ACC, 2.5)
    for pv in (0.9, 0.5, 0.1, 0.05):
        p.dot(pv, -_m.log(pv), 3.0, AMB)
    f.text(p.X(0.9), p.Y(-_m.log(0.9)) - 10, 'p=0.9 → 0.11', 10.5, AMB, 'end', '600')
    f.text(p.X(0.52), p.Y(-_m.log(0.5)) - 10, 'p=0.5 → 0.69', 10.5, AMB, 'start', '600')
    f.text(p.X(0.13), p.Y(-_m.log(0.1)) - 10, 'p=0.1 → 2.30', 10.5, AMB, 'start', '600')
    f.text(p.X(0.08), p.Y(-_m.log(0.05)) + 16, 'p=0.05 → 3.00', 10.5, AMB, 'start', '600')
    f.text(300, 266, '从 0.9 掉到 0.5，损失涨 6 倍；掉到 0.1，涨 20 倍——梯度也跟着放大',
           11.5, MUT, 'middle')
    f.text(300, 290, '交叉熵 = 真分布的熵 + KL 散度；真分布固定时，最小化交叉熵就是最小化 KL',
           11.5, TXT, 'middle', '600')
    return f.wrap()


# ==================== 登记表 ====================
FIGURES = {
    'ai/probability': [(('## 二、',), d_ai_ce)],
    'ai/map': [(('## 二、',), d_ai_route)],
    'applied/writing': [(('## 三、',), d_ap_writing)],
    'applied/modeling': [(('## 一、',), d_ap_model)],
    'applied/exam': [(('## 四、',), d_ap_review)],
    'applied/compute': [(('## 一、',), d_ap_float)],
    'gailv/transform': [(('## 一、',), d_pr_transform)],
    'gailv/rv': [(('## 二、',), d_pr_cdf)],
    'gailv/monte-carlo': [(('## 一、',), d_pr_mc)],
    'gailv/mgf': [(('## 一、',), d_pr_mgf)],
    'gailv/map': [(('## 三、',), d_pr_route)],
    'gailv/joint': [(('## 一、',), d_pr_joint)],
    'gailv/inference': [(('## 二、',), d_pr_ci)],
    'gailv/expect': [(('## 一、',), d_pr_expect)],
    'gailv/event': [(('## 二、',), d_pr_event)],
    'gailv/discrete-dist': [(('## 一、',), d_pr_discrete)],
    'gailv/conditional': [(('## 三、',), d_pr_bayes)],
    'gailv/conditional-expect': [(('## 一、',), d_pr_condexp)],
    'gailv/bridge': [(('## 一、',), d_pr_freq)],
    'lisan/tree': [(('## 二、',), d_ds_tree)],
    'lisan/set': [(('## 三、',), d_ds_incl)],
    'lisan/relation': [(('## 四、',), d_ds_equiv)],
    'lisan/recurrence': [(('## 一、',), d_ds_recur)],
    'lisan/proof': [(('## 一、',), d_ds_proof)],
    'lisan/predicate': [(('## 四、',), d_ds_quant)],
    'lisan/network': [(('## 二、',), d_ds_flow)],
    'lisan/map': [(('## 三、',), d_ds_route)],
    'lisan/logic': [(('## 二、',), d_ds_logic)],
    'lisan/graph': [(('## 一、',), d_ds_degree)],
    'lisan/generating': [(('## 一、',), d_ds_genfun)],
    'lisan/count': [(('## 一、',), d_ds_count)],
    'lisan/bridge': [(('## 四、',), d_ds_map)],
    'lisan/automata': [(('## 一、',), d_ds_dfa)],
    'xiandai/vector': [(('## 二、',), d_la_dep)],
    'xiandai/system': [(('## 三、',), d_la_solset)],
    'xiandai/space': [(('## 二、',), d_la_dim)],
    'xiandai/quadratic': [(('## 三、',), d_la_quad)],
    'xiandai/matrix': [(('## 二、',), d_la_matmul)],
    'xiandai/map': [(('## 四、',), d_la_pipeline)],
    'xiandai/linear-transform': [(('## 四、',), d_la_basis)],
    'xiandai/least-squares': [(('## 二、',), d_la_lsq)],
    'xiandai/jordan': [(('## 二、',), d_la_jordan)],
    'xiandai/inverse': [(('## 二、',), d_la_inverse)],
    'xiandai/inner-product': [(('## 一、',), d_la_proj)],
    'xiandai/determinant': [(('## 四、',), d_la_det)],
    'xiandai/bridge': [(('## 四、',), d_la_views)],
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
