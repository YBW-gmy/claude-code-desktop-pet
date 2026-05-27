import math
import tkinter as tk

# Clawd official colors
CL = "#DE886D"        # body
CL_DARK = "#C4735A"   # shadow/darker
BLACK = "#111111"
WHITE = "#FFFFFF"
RED = "#FF3D00"
GREY_Z = "#90A4AE"
GREY_Z2 = "#B0BEC5"

# Pixel grid scale (1 SVG unit = PX pixels)
PX = 10


def _px(x: float) -> float:
    return x * PX


def draw_idle_clawd(canvas: tk.Canvas, w: int, h: int, frame: int):
    canvas.delete("clawd")

    ox = (w - _px(15)) / 2
    oy = h - _px(6) - 20

    # Shadow
    canvas.create_rectangle(
        ox + _px(3), oy + _px(15), ox + _px(12), oy + _px(16),
        fill=BLACK, outline="", stipple="gray25", tags="clawd",
    )

    # Legs
    for lx in [3, 5, 9, 11]:
        canvas.create_rectangle(
            ox + _px(lx), oy + _px(12), ox + _px(lx + 1), oy + _px(15),
            fill=CL, outline="", tags="clawd",
        )

    # Body
    body_y = oy + _px(6)
    canvas.create_rectangle(
        ox + _px(2), body_y, ox + _px(13), body_y + _px(7),
        fill=CL, outline="", tags="clawd",
    )

    # Arms
    canvas.create_rectangle(
        ox + _px(0), oy + _px(9), ox + _px(2), oy + _px(11),
        fill=CL, outline="", tags="clawd",
    )
    canvas.create_rectangle(
        ox + _px(13), oy + _px(9), ox + _px(15), oy + _px(11),
        fill=CL, outline="", tags="clawd",
    )

    # Eyes (static, open)
    eye_y = body_y + _px(2)
    canvas.create_rectangle(ox + _px(4), eye_y, ox + _px(5), eye_y + _px(2),
                            fill=BLACK, outline="", tags="clawd")
    canvas.create_rectangle(ox + _px(10), eye_y, ox + _px(11), eye_y + _px(2),
                            fill=BLACK, outline="", tags="clawd")


def draw_alert_clawd(canvas: tk.Canvas, w: int, h: int, frame: int):
    canvas.delete("clawd")

    ox = (w - _px(16)) / 2
    oy = h - _px(6) - 40

    # Shadow
    canvas.create_rectangle(
        ox + _px(3), oy + _px(14), ox + _px(12), oy + _px(15),
        fill=BLACK, outline="", stipple="gray25", tags="clawd",
    )

    # Legs
    for lx in [3, 5, 9, 11]:
        canvas.create_rectangle(
            ox + _px(lx), oy + _px(11), ox + _px(lx + 1), oy + _px(15),
            fill=CL, outline="", tags="clawd",
        )

    # Body (static)
    body_y = oy + _px(4)
    canvas.create_rectangle(
        ox + _px(2), body_y, ox + _px(13), body_y + _px(7),
        fill=CL, outline="", tags="clawd",
    )

    # Left arm (raised slightly)
    canvas.create_rectangle(
        ox + _px(-1), body_y + _px(3), ox + _px(3), body_y + _px(5),
        fill=CL, outline="", tags="clawd",
    )

    # Right arm
    canvas.create_rectangle(
        ox + _px(13), body_y + _px(3), ox + _px(15), body_y + _px(5),
        fill=CL, outline="", tags="clawd",
    )

    # Eyes (static)
    eye_y = body_y + _px(2)
    canvas.create_rectangle(ox + _px(4), eye_y, ox + _px(5), eye_y + _px(2),
                            fill=BLACK, outline="", tags="clawd")
    canvas.create_rectangle(ox + _px(10), eye_y, ox + _px(11), eye_y + _px(2),
                            fill=BLACK, outline="", tags="clawd")

    # Exclamation (static)
    ex_x = ox + _px(14)
    ex_y = oy - _px(2)
    canvas.create_rectangle(ex_x, ex_y, ex_x + _px(1.5), ex_y + _px(3),
                            fill=RED, outline="", tags="clawd")
    canvas.create_rectangle(ex_x, ex_y + _px(3.5), ex_x + _px(1.5), ex_y + _px(5),
                            fill=RED, outline="", tags="clawd")


def draw_sleep_clawd(canvas: tk.Canvas, w: int, h: int, frame: int):
    """Not used yet - for future sleep/zzz state."""
    canvas.delete("all")

    ox = (w - _px(17)) / 2
    oy = h - _px(6) - 20

    # Shadow
    canvas.create_rectangle(ox - _px(2), oy + _px(15), ox + _px(17), oy + _px(16),
                            fill=BLACK, outline="", stipple="gray25")

    # ZZZ
    zzz_drift = math.sin(frame * 0.06) * 3
    for i, (zx_off, zy_off, size) in enumerate([
        (5, -3, 1.0), (10, -8, 0.7), (14, -12, 0.5),
    ]):
        zx = ox + _px(zx_off)
        zy = oy + _px(zy_off + zzz_drift * (i + 1) * 0.5)
        s = PX * size * 0.6
        c = [GREY_Z, GREY_Z2, GREY_Z2][i]
        # Pixel Z
        canvas.create_rectangle(zx, zy, zx + s * 4, zy + s, fill=c, outline="")
        canvas.create_rectangle(zx + s * 2, zy + s, zx + s * 3, zy + s * 2, fill=c, outline="")
        canvas.create_rectangle(zx + s, zy + s * 2, zx + s * 2, zy + s * 3, fill=c, outline="")
        canvas.create_rectangle(zx, zy + s * 3, zx + s * 4, zy + s * 4, fill=c, outline="")

    # Legs (relaxed, pointing up)
    for lx in [3, 5, 9, 11]:
        canvas.create_rectangle(ox + _px(lx), oy + _px(9), ox + _px(lx + 1), oy + _px(10),
                                fill=CL, outline="")

    # Flattened body
    canvas.create_rectangle(ox + _px(1), oy + _px(10), ox + _px(14), oy + _px(15),
                            fill=CL, outline="")

    # Arms spread
    canvas.create_rectangle(ox - _px(1), oy + _px(13), ox + _px(1), oy + _px(15),
                            fill=CL, outline="")
    canvas.create_rectangle(ox + _px(14), oy + _px(13), ox + _px(16), oy + _px(15),
                            fill=CL, outline="")

    # Shut eyes
    canvas.create_rectangle(ox + _px(3.5), oy + _px(12.5), ox + _px(5.5), oy + _px(12.9),
                            fill=BLACK, outline="")
    canvas.create_rectangle(ox + _px(9.5), oy + _px(12.5), ox + _px(11.5), oy + _px(12.9),
                            fill=BLACK, outline="")


def draw_speech_bubble(canvas: tk.Canvas, tool_name: str, tool_input: dict):
    bx, by = 10, 5
    bw, bh = 180, 110

    canvas.create_rectangle(bx, by, bx + bw, by + bh, fill=WHITE,
                            outline="#CCCCCC", width=2, tags="bubble")
    canvas.create_polygon(bx + bw // 2 - 8, by + bh, bx + bw // 2 + 8, by + bh,
                          bx + bw // 2, by + bh + 15, fill=WHITE,
                          outline="#CCCCCC", width=2, tags="bubble")
    canvas.create_line(bx + bw // 2 - 7, by + bh, bx + bw // 2 + 7, by + bh,
                       fill=WHITE, width=3, tags="bubble")

    canvas.create_text(bx + bw // 2, by + 15, text="Permission",
                       font=("Arial", 11, "bold"), fill="#333333", tags="bubble")
    canvas.create_line(bx + 12, by + 28, bx + bw - 12, by + 28,
                       fill="#E0E0E0", tags="bubble")
    canvas.create_text(bx + bw // 2, by + 40, text=f"Tool: {tool_name}",
                       font=("Arial", 9, "bold"), fill="#555555", tags="bubble")

    input_str = str(tool_input)
    if len(input_str) > 80:
        input_str = input_str[:77] + "..."
    for line in _wrap_text(input_str, 36)[:3]:
        pass  # abbreviated below

    lines = _wrap_text(input_str, 28)
    y_off = by + 58
    for line in lines[:3]:
        canvas.create_text(bx + 12, y_off, text=line, anchor="w",
                           font=("Consolas", 8), fill="#777777", tags="bubble")
        y_off += 14

    btn_y = by + bh + 22
    canvas.create_rectangle(bx + 15, btn_y, bx + 85, btn_y + 30,
                            fill="#4CAF50", outline="#388E3C", tags=("bubble", "approve_btn"))
    canvas.create_text(bx + 50, btn_y + 15, text="Approve",
                       font=("Arial", 10, "bold"), fill=WHITE,
                       tags=("bubble", "approve_btn"))
    canvas.create_rectangle(bx + 95, btn_y, bx + 165, btn_y + 30,
                            fill="#F44336", outline="#D32F2F", tags=("bubble", "deny_btn"))
    canvas.create_text(bx + 130, btn_y + 15, text="Deny",
                       font=("Arial", 10, "bold"), fill=WHITE,
                       tags=("bubble", "deny_btn"))


def draw_question_bubble(canvas: tk.Canvas, text: str):
    bx, by = 10, 5
    bw, bh = 180, 100

    canvas.create_rectangle(bx, by, bx + bw, by + bh, fill=WHITE,
                            outline="#CCCCCC", width=2, tags="bubble")
    canvas.create_polygon(bx + bw // 2 - 8, by + bh, bx + bw // 2 + 8, by + bh,
                          bx + bw // 2, by + bh + 15, fill=WHITE,
                          outline="#CCCCCC", width=2, tags="bubble")
    canvas.create_line(bx + bw // 2 - 7, by + bh, bx + bw // 2 + 7, by + bh,
                       fill=WHITE, width=3, tags="bubble")

    canvas.create_text(bx + bw // 2, by + 14, text="Question",
                       font=("Arial", 11, "bold"), fill="#FF9800", tags="bubble")
    canvas.create_line(bx + 12, by + 26, bx + bw - 12, by + 26,
                       fill="#E0E0E0", tags="bubble")

    lines = _wrap_text(text, 30)
    y_off = by + 36
    for line in lines[:4]:
        canvas.create_text(bx + 12, y_off, text=line, anchor="w",
                           font=("Arial", 9), fill="#555555", tags="bubble")
        y_off += 16


def _wrap_text(text: str, max_chars: int) -> list[str]:
    lines = []
    while len(text) > max_chars:
        lines.append(text[:max_chars])
        text = text[max_chars:]
    if text:
        lines.append(text)
    return lines
