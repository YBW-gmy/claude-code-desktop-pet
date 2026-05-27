import tkinter as tk
from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_BG,
    STATE_IDLE, STATE_ALERT, STATE_WAITING, STATE_QUESTION,
    POLL_INTERVAL_MS, ANIMATION_INTERVAL_MS,
)
from state_manager import state, PendingRequest
from cat_drawings import draw_idle_clawd, draw_alert_clawd, draw_speech_bubble, draw_question_bubble


class DesktopPet:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("桌宠")

        sc_w = self.root.winfo_screenwidth()
        sc_h = self.root.winfo_screenheight()
        x = sc_w - WINDOW_WIDTH - 20
        y = (sc_h - WINDOW_HEIGHT) // 2

        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")
        self.root.overrideredirect(True)
        self.root.wm_attributes("-topmost", True)
        self.root.wm_attributes("-transparentcolor", WINDOW_BG)
        self.root.configure(bg=WINDOW_BG)

        self.canvas = tk.Canvas(
            self.root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT,
            bg=WINDOW_BG, highlightthickness=0,
        )
        self.canvas.pack()

        self.frame = 0
        self.current_state = STATE_IDLE
        self.current_request: PendingRequest | None = None
        self._cooldown = 0

        # Drag support
        self._drag_x = 0
        self._drag_y = 0
        self.canvas.bind("<ButtonPress-1>", self._on_drag_start)
        self.canvas.bind("<B1-Motion>", self._on_drag_move)
        self.canvas.bind("<Button-3>", self._on_right_click)

        self._start_animation()
        self._start_polling()

    # ---- Window positioning ----

    def _on_drag_start(self, event):
        self._drag_x = event.x
        self._drag_y = event.y

    def _on_drag_move(self, event):
        x = self.root.winfo_x() + event.x - self._drag_x
        y = self.root.winfo_y() + event.y - self._drag_y
        self.root.geometry(f"+{x}+{y}")

    def _on_right_click(self, event):
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="Quit", command=self._quit)
        menu.post(event.x_root, event.y_root)

    def _quit(self):
        self.root.destroy()

    # ---- Animation ----

    def _start_animation(self):
        self.frame += 1

        if self.current_state == STATE_IDLE:
            draw_idle_clawd(self.canvas, WINDOW_WIDTH, WINDOW_HEIGHT, self.frame)
        elif self.current_state in (STATE_ALERT, STATE_WAITING):
            draw_alert_clawd(self.canvas, WINDOW_WIDTH, WINDOW_HEIGHT, self.frame)
        elif self.current_state == STATE_QUESTION:
            draw_alert_clawd(self.canvas, WINDOW_WIDTH, WINDOW_HEIGHT, self.frame)

        self.root.after(ANIMATION_INTERVAL_MS, self._start_animation)

    # ---- Polling for requests ----

    def _start_polling(self):
        if self._cooldown > 0:
            self._cooldown -= 1
        elif self.current_state == STATE_IDLE:
            req = state.get_next()
            if req is not None:
                if req.is_notification:
                    self._show_question(req)
                else:
                    self._show_prompt(req)
        self.root.after(POLL_INTERVAL_MS, self._start_polling)

    def _show_question(self, req: PendingRequest):
        self.current_request = req
        self.current_state = STATE_QUESTION

        questions = req.tool_input.get("questions", [])
        question_text = ""
        if questions:
            q = questions[0]
            question_text = q.get("question", "")
            options = q.get("options", [])
            if options:
                labels = [o.get("label", "") for o in options]
                question_text += "\n" + " | ".join(labels)

        draw_question_bubble(self.canvas, question_text)

        # Auto-dismiss after 6 seconds
        self.root.after(6000, self._dismiss_question)

    def _dismiss_question(self):
        if self.current_state == STATE_QUESTION:
            self.canvas.delete("bubble")
            self.canvas.delete("question_btn")
            self.current_request = None
            self.current_state = STATE_IDLE
            self._cooldown = 30

    def _show_prompt(self, req: PendingRequest):
        self.current_request = req
        self.current_state = STATE_ALERT

        draw_speech_bubble(self.canvas, req.tool_name, req.tool_input)

        self.canvas.tag_bind("approve_btn", "<Button-1>",
                             lambda e: self._on_decide("allow"))
        self.canvas.tag_bind("deny_btn", "<Button-1>",
                             lambda e: self._on_decide("deny"))

    def _on_decide(self, decision: str):
        if self.current_request:
            state.resolve(self.current_request.request_id, decision)
        self.canvas.delete("bubble")
        self.current_request = None
        self.current_state = STATE_IDLE
        self._cooldown = 30  # ~3 seconds before next alert

    def run(self):
        self.root.mainloop()
