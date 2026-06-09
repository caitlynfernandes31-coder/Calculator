
import tkinter as tk
from datetime import datetime


class DigitalClock:
    """A digital clock widget with customizable appearance."""

    def __init__(
        self,
        root: tk.Tk,
        font: tuple = ("Helvetica", 80, "bold"),
        bg_color: str = "#1a1a2e",
        fg_color: str = "#00ff88",
        date_font: tuple = ("Helvetica", 24),
    ):
        self.root = root
        self.root.title("Digital Clock")
        self.root.configure(bg=bg_color)
        self.root.resizable(True, True)

        # Time display
        self.time_label = tk.Label(
            root,
            font=font,
            bg=bg_color,
            fg=fg_color,
        )
        self.time_label.pack(expand=True, padx=40, pady=(40, 10))

        # Date display
        self.date_label = tk.Label(
            root,
            font=date_font,
            bg=bg_color,
            fg=fg_color,
        )
        self.date_label.pack(expand=True, padx=40, pady=(0, 40))

        self._update_clock()

    def _update_clock(self) -> None:
        """Update the clock display every second."""
        now = datetime.now()

        # Format time as HH:MM:SS
        time_string = now.strftime("%H:%M:%S")
        self.time_label.config(text=time_string)

        # Format date as Day, Month DD, YYYY
        date_string = now.strftime("%A, %B %d, %Y")
        self.date_label.config(text=date_string)

        # Schedule next update in 1 second
        self.root.after(1000, self._update_clock)


def main() -> None:
    """Initialize and run the digital clock application."""
    root = tk.Tk()

    # Center window on screen
    window_width, window_height = 500, 250
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")

    DigitalClock(root)
    root.mainloop()


if __name__ == "__main__":
    main()
