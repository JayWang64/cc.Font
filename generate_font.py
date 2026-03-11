#!/usr/bin/env python3
"""
Generate a custom handwritten-style TTF font based on hand-drawn character samples.
The glyphs are designed to match a casual, rounded, marker-pen handwriting style.
"""

from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import TTFont
import math
import struct


def build_font():
    """Build the complete handwritten font."""

    # Font metrics
    UNITS_PER_EM = 1000
    ASCENT = 800
    DESCENT = -200
    CAP_HEIGHT = 700
    X_HEIGHT = 500

    # Character set
    chars = (
        list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789")
        + [" ", ".", ",", "!", "?", "-", "'", '"', "(", ")", ":", ";"]
    )
    glyph_names = [".notdef", "space"] + [f"uni{ord(c):04X}" for c in chars if c != " "]
    char_map = {ord(" "): "space"}
    for c in chars:
        if c != " ":
            char_map[ord(c)] = f"uni{ord(c):04X}"

    # Create font builder
    fb = FontBuilder(UNITS_PER_EM, isTTF=True)
    fb.setupGlyphOrder(glyph_names)
    fb.setupCharacterMap(char_map)

    # Define glyph drawings - each glyph is defined as a series of drawing commands
    # Using quadratic bezier curves (TrueType) to create hand-drawn looking strokes

    def draw_notdef(pen):
        # Simple rectangle
        pen.moveTo((50, 0))
        pen.lineTo((50, 700))
        pen.lineTo((450, 700))
        pen.lineTo((450, 0))
        pen.closePath()
        pen.moveTo((100, 50))
        pen.lineTo((400, 50))
        pen.lineTo((400, 650))
        pen.lineTo((100, 650))
        pen.closePath()

    # Stroke width for the handwritten style
    SW = 75  # stroke half-width

    def thick_line(pen, x1, y1, x2, y2, w=SW):
        """Draw a thick line segment as a filled rectangle."""
        dx = x2 - x1
        dy = y2 - y1
        length = math.sqrt(dx * dx + dy * dy)
        if length == 0:
            return
        nx = -dy / length * w
        ny = dx / length * w
        pen.moveTo((x1 + nx, y1 + ny))
        pen.lineTo((x2 + nx, y2 + ny))
        pen.lineTo((x2 - nx, y2 - ny))
        pen.lineTo((x1 - nx, y1 - ny))
        pen.closePath()

    def thick_arc(pen, cx, cy, rx, ry, start_deg, end_deg, w=SW, segments=16):
        """Draw a thick arc as a filled shape."""
        start = math.radians(start_deg)
        end = math.radians(end_deg)
        points_outer = []
        points_inner = []
        for i in range(segments + 1):
            t = start + (end - start) * i / segments
            cos_t = math.cos(t)
            sin_t = math.sin(t)
            points_outer.append((cx + (rx + w) * cos_t, cy + (ry + w) * sin_t))
            points_inner.append((cx + (rx - w) * cos_t, cy + (ry - w) * sin_t))

        pen.moveTo(points_outer[0])
        for p in points_outer[1:]:
            pen.lineTo(p)
        for p in reversed(points_inner):
            pen.lineTo(p)
        pen.closePath()

    def thick_circle(pen, cx, cy, rx, ry, w=SW, segments=24):
        """Draw a thick circle/ellipse outline."""
        thick_arc(pen, cx, cy, rx, ry, 0, 360, w, segments)

    def filled_circle(pen, cx, cy, r, segments=16):
        """Draw a filled circle (for dots)."""
        points = []
        for i in range(segments):
            t = 2 * math.pi * i / segments
            points.append((cx + r * math.cos(t), cy + r * math.sin(t)))
        pen.moveTo(points[0])
        for p in points[1:]:
            pen.lineTo(p)
        pen.closePath()

    # =============================================
    # GLYPH DEFINITIONS
    # =============================================

    def draw_A(pen):
        # Left diagonal
        thick_line(pen, 60, 0, 250, 700, SW)
        # Right diagonal
        thick_line(pen, 250, 700, 440, 0, SW)
        # Crossbar
        thick_line(pen, 130, 280, 370, 290, SW)

    def draw_B(pen):
        # Vertical stroke
        thick_line(pen, 80, 0, 80, 700, SW)
        # Top bump
        thick_arc(pen, 80, 530, 230, 170, -90, 90, SW, 12)
        # Bottom bump
        thick_arc(pen, 80, 200, 260, 200, -90, 90, SW, 12)

    def draw_C(pen):
        thick_arc(pen, 270, 350, 220, 350, 40, 320, SW, 18)

    def draw_D(pen):
        thick_line(pen, 80, 0, 80, 700, SW)
        thick_arc(pen, 80, 350, 310, 350, -90, 90, SW, 16)

    def draw_E(pen):
        thick_line(pen, 80, 0, 80, 700, SW)
        thick_line(pen, 80, 700, 400, 695, SW)
        thick_line(pen, 80, 370, 340, 365, SW)
        thick_line(pen, 80, 0, 400, 5, SW)

    def draw_F(pen):
        thick_line(pen, 80, 0, 80, 700, SW)
        thick_line(pen, 80, 700, 400, 695, SW)
        thick_line(pen, 80, 370, 320, 365, SW)

    def draw_G(pen):
        thick_arc(pen, 270, 350, 230, 350, 30, 330, SW, 18)
        thick_line(pen, 490, 350, 490, 50, SW)  # Right vertical part (short)
        thick_line(pen, 300, 350, 490, 350, SW)  # Horizontal inward bar

    def draw_H(pen):
        thick_line(pen, 70, 0, 70, 700, SW)
        thick_line(pen, 430, 0, 430, 700, SW)
        thick_line(pen, 70, 360, 430, 360, SW)

    def draw_I(pen):
        thick_line(pen, 200, 0, 200, 700, SW)
        thick_line(pen, 120, 700, 280, 700, SW)
        thick_line(pen, 120, 0, 280, 0, SW)

    def draw_J(pen):
        thick_line(pen, 320, 700, 320, 150, SW)
        thick_arc(pen, 190, 150, 130, 150, -90, 0, SW, 10)

    def draw_K(pen):
        thick_line(pen, 80, 0, 80, 700, SW)
        thick_line(pen, 80, 340, 420, 700, SW)
        thick_line(pen, 80, 340, 420, 0, SW)

    def draw_L(pen):
        thick_line(pen, 80, 0, 80, 700, SW)
        thick_line(pen, 80, 0, 380, 5, SW)

    def draw_M(pen):
        thick_line(pen, 60, 0, 60, 700, SW)
        thick_line(pen, 60, 700, 270, 300, SW)
        thick_line(pen, 270, 300, 480, 700, SW)
        thick_line(pen, 480, 700, 480, 0, SW)

    def draw_N(pen):
        thick_line(pen, 70, 0, 70, 700, SW)
        thick_line(pen, 70, 700, 430, 0, SW)
        thick_line(pen, 430, 0, 430, 700, SW)

    def draw_O(pen):
        thick_circle(pen, 250, 350, 220, 340, SW)

    def draw_P(pen):
        thick_line(pen, 80, 0, 80, 700, SW)
        thick_arc(pen, 80, 530, 260, 170, -90, 90, SW, 12)

    def draw_Q(pen):
        thick_circle(pen, 250, 350, 220, 340, SW)
        # Tail
        thick_line(pen, 310, 120, 460, -30, SW)

    def draw_R(pen):
        thick_line(pen, 80, 0, 80, 700, SW)
        thick_arc(pen, 80, 530, 250, 170, -90, 90, SW, 12)
        thick_line(pen, 240, 360, 430, 0, SW)

    def draw_S(pen):
        thick_arc(pen, 240, 530, 190, 170, 30, 270, SW, 14)
        thick_arc(pen, 260, 190, 200, 190, 210, 450, SW, 14)

    def draw_T(pen):
        thick_line(pen, 40, 700, 460, 695, SW)
        thick_line(pen, 250, 700, 250, 0, SW)

    def draw_U(pen):
        thick_line(pen, 70, 700, 70, 200, SW)
        thick_arc(pen, 250, 200, 180, 200, 180, 360, SW, 12)
        thick_line(pen, 430, 200, 430, 700, SW)

    def draw_V(pen):
        thick_line(pen, 50, 700, 250, 0, SW)
        thick_line(pen, 250, 0, 450, 700, SW)

    def draw_W(pen):
        thick_line(pen, 30, 700, 140, 0, SW)
        thick_line(pen, 140, 0, 250, 450, SW)
        thick_line(pen, 250, 450, 360, 0, SW)
        thick_line(pen, 360, 0, 470, 700, SW)

    def draw_X(pen):
        thick_line(pen, 60, 0, 440, 700, SW)
        thick_line(pen, 60, 700, 440, 0, SW)

    def draw_Y(pen):
        thick_line(pen, 50, 700, 250, 370, SW)
        thick_line(pen, 450, 700, 250, 370, SW)
        thick_line(pen, 250, 370, 250, 0, SW)

    def draw_Z(pen):
        thick_line(pen, 60, 700, 440, 695, SW)
        thick_line(pen, 440, 700, 60, 0, SW)
        thick_line(pen, 60, 0, 440, 5, SW)

    # Lowercase letters
    def draw_a(pen):
        thick_circle(pen, 250, 240, 180, 220, SW-10)
        thick_line(pen, 420, 0, 420, 480, SW-10)

    def draw_b(pen):
        thick_line(pen, 80, 0, 80, 720, SW-10)
        thick_circle(pen, 250, 240, 180, 220, SW-10)

    def draw_c(pen):
        thick_arc(pen, 240, 250, 180, 240, 40, 320, SW-10, 14)

    def draw_d(pen):
        thick_circle(pen, 250, 240, 180, 220, SW-10)
        thick_line(pen, 420, 0, 420, 720, SW-10)

    def draw_e(pen):
        thick_line(pen, 70, 260, 410, 270, SW-10)
        thick_arc(pen, 240, 250, 180, 240, 0, 320, SW-10, 16)

    def draw_f(pen):
        thick_arc(pen, 200, 600, 130, 120, 0, 180, SW-10, 10)
        thick_line(pen, 70, 600, 70, 0, SW-10)
        thick_line(pen, 20, 480, 200, 480, SW-10)

    def draw_g(pen):
        thick_circle(pen, 250, 280, 180, 200, SW-10)
        thick_line(pen, 420, 480, 420, -80, SW-10)
        thick_arc(pen, 260, -80, 160, 120, -90, 0, SW-10, 8)

    def draw_h(pen):
        thick_line(pen, 80, 0, 80, 720, SW-10)
        thick_arc(pen, 250, 380, 170, 140, 0, 180, SW-10, 10)
        thick_line(pen, 420, 380, 420, 0, SW-10)

    def draw_i(pen):
        thick_line(pen, 200, 0, 200, 480, SW-10)
        filled_circle(pen, 200, 600, 50)

    def draw_j(pen):
        thick_line(pen, 250, 480, 250, -60, SW-10)
        thick_arc(pen, 140, -60, 110, 100, -90, 0, SW-10, 8)
        filled_circle(pen, 250, 600, 50)

    def draw_k(pen):
        thick_line(pen, 80, 0, 80, 720, SW-10)
        thick_line(pen, 80, 260, 370, 490, SW-10)
        thick_line(pen, 80, 260, 370, 0, SW-10)

    def draw_l(pen):
        thick_line(pen, 200, 0, 200, 720, SW-10)

    def draw_m(pen):
        thick_line(pen, 50, 0, 50, 480, SW-10)
        thick_arc(pen, 170, 380, 120, 110, 0, 180, SW-10, 8)
        thick_line(pen, 290, 380, 290, 0, SW-10)
        thick_arc(pen, 400, 380, 120, 110, 0, 180, SW-10, 8)
        thick_line(pen, 520, 380, 520, 0, SW-10)

    def draw_n(pen):
        thick_line(pen, 80, 0, 80, 480, SW-10)
        thick_arc(pen, 250, 380, 170, 120, 0, 180, SW-10, 10)
        thick_line(pen, 420, 380, 420, 0, SW-10)

    def draw_o(pen):
        thick_circle(pen, 250, 250, 190, 240, SW-10)

    def draw_p(pen):
        thick_line(pen, 80, -200, 80, 480, SW-10)
        thick_circle(pen, 250, 260, 180, 220, SW-10)

    def draw_q(pen):
        thick_circle(pen, 250, 260, 180, 220, SW-10)
        thick_line(pen, 420, -200, 420, 480, SW-10)

    def draw_r(pen):
        thick_line(pen, 100, 0, 100, 480, SW-10)
        thick_arc(pen, 250, 380, 170, 120, 40, 180, SW-10, 8)

    def draw_s(pen):
        thick_arc(pen, 230, 370, 140, 110, 30, 270, SW-10, 10)
        thick_arc(pen, 250, 140, 150, 120, 210, 450, SW-10, 10)

    def draw_t(pen):
        thick_line(pen, 160, 600, 160, 60, SW-10)
        thick_line(pen, 60, 460, 310, 460, SW-10)
        thick_arc(pen, 280, 60, 90, 60, -90, 0, SW-10, 6)

    def draw_u(pen):
        thick_line(pen, 80, 480, 80, 150, SW-10)
        thick_arc(pen, 250, 150, 170, 150, 180, 360, SW-10, 10)
        thick_line(pen, 420, 150, 420, 480, SW-10)

    def draw_v(pen):
        thick_line(pen, 50, 480, 240, 0, SW-10)
        thick_line(pen, 240, 0, 430, 480, SW-10)

    def draw_w(pen):
        thick_line(pen, 30, 480, 130, 0, SW-10)
        thick_line(pen, 130, 0, 230, 350, SW-10)
        thick_line(pen, 230, 350, 330, 0, SW-10)
        thick_line(pen, 330, 0, 430, 480, SW-10)

    def draw_x(pen):
        thick_line(pen, 60, 0, 400, 480, SW-10)
        thick_line(pen, 60, 480, 400, 0, SW-10)

    def draw_y(pen):
        thick_line(pen, 60, 480, 240, 100, SW-10)
        thick_line(pen, 420, 480, 150, -180, SW-10)

    def draw_z(pen):
        thick_line(pen, 60, 480, 400, 475, SW-10)
        thick_line(pen, 400, 480, 60, 0, SW-10)
        thick_line(pen, 60, 0, 400, 5, SW-10)

    # Digits
    def draw_0(pen):
        thick_circle(pen, 250, 350, 200, 340, SW)

    def draw_1(pen):
        thick_line(pen, 250, 0, 250, 700, SW)
        thick_line(pen, 150, 580, 250, 700, SW)
        thick_line(pen, 130, 0, 370, 0, SW)

    def draw_2(pen):
        thick_arc(pen, 250, 520, 200, 180, 0, 220, SW, 12)
        thick_line(pen, 100, 380, 60, 0, SW)
        thick_line(pen, 60, 0, 440, 5, SW)

    def draw_3(pen):
        thick_arc(pen, 220, 530, 190, 170, -60, 180, SW, 12)
        thick_arc(pen, 230, 190, 210, 190, 180, 420, SW, 12)

    def draw_4(pen):
        thick_line(pen, 320, 0, 320, 700, SW)
        thick_line(pen, 320, 700, 50, 260, SW)
        thick_line(pen, 50, 260, 440, 260, SW)

    def draw_5(pen):
        thick_line(pen, 400, 700, 100, 695, SW)
        thick_line(pen, 100, 700, 80, 400, SW)
        thick_arc(pen, 240, 200, 210, 200, 200, 450, SW, 14)

    def draw_6(pen):
        thick_arc(pen, 250, 230, 200, 230, 0, 360, SW, 18)
        thick_line(pen, 55, 260, 200, 700, SW)

    def draw_7(pen):
        thick_line(pen, 60, 700, 440, 695, SW)
        thick_line(pen, 440, 700, 200, 0, SW)

    def draw_8(pen):
        thick_circle(pen, 250, 530, 170, 170, SW)
        thick_circle(pen, 250, 190, 195, 190, SW)

    def draw_9(pen):
        thick_circle(pen, 250, 480, 200, 220, SW)
        thick_line(pen, 445, 440, 320, 0, SW)

    # Punctuation
    def draw_period(pen):
        filled_circle(pen, 150, 50, 60)

    def draw_comma(pen):
        filled_circle(pen, 150, 50, 55)
        thick_line(pen, 150, 50, 100, -80, SW-15)

    def draw_exclam(pen):
        thick_line(pen, 200, 250, 200, 700, SW)
        filled_circle(pen, 200, 60, 55)

    def draw_question(pen):
        thick_arc(pen, 230, 530, 180, 170, -20, 230, SW, 12)
        thick_line(pen, 220, 360, 220, 250, SW)
        filled_circle(pen, 220, 60, 55)

    def draw_hyphen(pen):
        thick_line(pen, 80, 300, 370, 305, SW)

    def draw_apostrophe(pen):
        thick_line(pen, 200, 700, 180, 560, SW-15)

    def draw_quote(pen):
        thick_line(pen, 150, 700, 130, 560, SW-15)
        thick_line(pen, 300, 700, 280, 560, SW-15)

    def draw_lparen(pen):
        thick_arc(pen, 350, 350, 250, 400, 140, 220, SW, 14)

    def draw_rparen(pen):
        thick_arc(pen, 50, 350, 250, 400, -40, 40, SW, 14)

    def draw_colon(pen):
        filled_circle(pen, 200, 380, 55)
        filled_circle(pen, 200, 80, 55)

    def draw_semicolon(pen):
        filled_circle(pen, 200, 380, 55)
        filled_circle(pen, 200, 80, 55)
        thick_line(pen, 200, 80, 150, -40, SW-15)

    # Map glyph names to draw functions and widths
    glyph_data = {
        ".notdef": (draw_notdef, 500),
        "space": (None, 300),
        # Uppercase
        f"uni{ord('A'):04X}": (draw_A, 500),
        f"uni{ord('B'):04X}": (draw_B, 480),
        f"uni{ord('C'):04X}": (draw_C, 500),
        f"uni{ord('D'):04X}": (draw_D, 500),
        f"uni{ord('E'):04X}": (draw_E, 470),
        f"uni{ord('F'):04X}": (draw_F, 440),
        f"uni{ord('G'):04X}": (draw_G, 560),
        f"uni{ord('H'):04X}": (draw_H, 500),
        f"uni{ord('I'):04X}": (draw_I, 400),
        f"uni{ord('J'):04X}": (draw_J, 420),
        f"uni{ord('K'):04X}": (draw_K, 500),
        f"uni{ord('L'):04X}": (draw_L, 440),
        f"uni{ord('M'):04X}": (draw_M, 540),
        f"uni{ord('N'):04X}": (draw_N, 500),
        f"uni{ord('O'):04X}": (draw_O, 500),
        f"uni{ord('P'):04X}": (draw_P, 460),
        f"uni{ord('Q'):04X}": (draw_Q, 520),
        f"uni{ord('R'):04X}": (draw_R, 500),
        f"uni{ord('S'):04X}": (draw_S, 480),
        f"uni{ord('T'):04X}": (draw_T, 500),
        f"uni{ord('U'):04X}": (draw_U, 500),
        f"uni{ord('V'):04X}": (draw_V, 500),
        f"uni{ord('W'):04X}": (draw_W, 520),
        f"uni{ord('X'):04X}": (draw_X, 500),
        f"uni{ord('Y'):04X}": (draw_Y, 500),
        f"uni{ord('Z'):04X}": (draw_Z, 500),
        # Lowercase
        f"uni{ord('a'):04X}": (draw_a, 480),
        f"uni{ord('b'):04X}": (draw_b, 480),
        f"uni{ord('c'):04X}": (draw_c, 440),
        f"uni{ord('d'):04X}": (draw_d, 480),
        f"uni{ord('e'):04X}": (draw_e, 460),
        f"uni{ord('f'):04X}": (draw_f, 340),
        f"uni{ord('g'):04X}": (draw_g, 480),
        f"uni{ord('h'):04X}": (draw_h, 480),
        f"uni{ord('i'):04X}": (draw_i, 300),
        f"uni{ord('j'):04X}": (draw_j, 340),
        f"uni{ord('k'):04X}": (draw_k, 440),
        f"uni{ord('l'):04X}": (draw_l, 300),
        f"uni{ord('m'):04X}": (draw_m, 580),
        f"uni{ord('n'):04X}": (draw_n, 480),
        f"uni{ord('o'):04X}": (draw_o, 480),
        f"uni{ord('p'):04X}": (draw_p, 480),
        f"uni{ord('q'):04X}": (draw_q, 480),
        f"uni{ord('r'):04X}": (draw_r, 380),
        f"uni{ord('s'):04X}": (draw_s, 420),
        f"uni{ord('t'):04X}": (draw_t, 380),
        f"uni{ord('u'):04X}": (draw_u, 480),
        f"uni{ord('v'):04X}": (draw_v, 470),
        f"uni{ord('w'):04X}": (draw_w, 480),
        f"uni{ord('x'):04X}": (draw_x, 460),
        f"uni{ord('y'):04X}": (draw_y, 470),
        f"uni{ord('z'):04X}": (draw_z, 460),
        # Digits
        f"uni{ord('0'):04X}": (draw_0, 500),
        f"uni{ord('1'):04X}": (draw_1, 420),
        f"uni{ord('2'):04X}": (draw_2, 500),
        f"uni{ord('3'):04X}": (draw_3, 480),
        f"uni{ord('4'):04X}": (draw_4, 500),
        f"uni{ord('5'):04X}": (draw_5, 480),
        f"uni{ord('6'):04X}": (draw_6, 480),
        f"uni{ord('7'):04X}": (draw_7, 500),
        f"uni{ord('8'):04X}": (draw_8, 500),
        f"uni{ord('9'):04X}": (draw_9, 500),
        # Punctuation
        f"uni{ord('.'):04X}": (draw_period, 300),
        f"uni{ord(','):04X}": (draw_comma, 300),
        f"uni{ord('!'):04X}": (draw_exclam, 350),
        f"uni{ord('?'):04X}": (draw_question, 450),
        f"uni{ord('-'):04X}": (draw_hyphen, 420),
        f"uni{ord(chr(39)):04X}": (draw_apostrophe, 300),
        f"uni{ord(chr(34)):04X}": (draw_quote, 400),
        f"uni{ord('('):04X}": (draw_lparen, 350),
        f"uni{ord(')'):04X}": (draw_rparen, 350),
        f"uni{ord(':'):04X}": (draw_colon, 300),
        f"uni{ord(';'):04X}": (draw_semicolon, 300),
    }

    # Build glyph table
    fb.setupGlyf({})
    font = fb.font
    glyf_table = font["glyf"]

    metrics = {}
    for glyph_name in glyph_names:
        if glyph_name in glyph_data:
            draw_func, width = glyph_data[glyph_name]
            if draw_func is not None:
                pen = glyf_table.table.glyphs[glyph_name] if glyph_name in glyf_table else None
                from fontTools.pens.ttGlyphPen import TTGlyphPen
                ttpen = TTGlyphPen(None)
                draw_func(ttpen)
                glyf_table[glyph_name] = ttpen.glyph()
            else:
                from fontTools.ttLib.tables._g_l_y_f import Glyph
                glyf_table[glyph_name] = Glyph()
            metrics[glyph_name] = (width, 0)
        else:
            from fontTools.ttLib.tables._g_l_y_f import Glyph
            glyf_table[glyph_name] = Glyph()
            metrics[glyph_name] = (500, 0)

    fb.setupHorizontalMetrics(metrics)

    fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT)
    fb.setupNameTable({
        "familyName": "JayHandwriting",
        "styleName": "Regular",
        "psName": "JayHandwriting-Regular",
        "manufacturer": "Custom",
        "designer": "Jay Wang",
        "description": "A custom handwritten font created from hand-drawn character samples",
        "vendorURL": "",
        "designerURL": "",
        "licenseDescription": "Free for personal use",
        "licenseInfoURL": "",
        "version": "Version 1.0",
    })

    fb.setupOS2(
        sTypoAscender=ASCENT,
        sTypoDescender=DESCENT,
        sTypoLineGap=0,
        usWinAscent=ASCENT,
        usWinDescent=abs(DESCENT),
        sxHeight=X_HEIGHT,
        sCapHeight=CAP_HEIGHT,
        fsType=0,  # Installable embedding
    )

    fb.setupPost()

    # Save font
    output_path = "/home/user/cc.Font/JayHandwriting-Regular.ttf"
    fb.font.save(output_path)
    print(f"Font saved to {output_path}")

    return output_path


if __name__ == "__main__":
    build_font()
