from __future__ import annotations

import logging
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from renderer import run_batch

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Framed Renderer Demo")
        self.geometry("700x260")
        self.resizable(False, False)

        self.csv_var = tk.StringVar()
        self.art_var = tk.StringVar()
        self.asset_var = tk.StringVar()
        self.out_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Ready")

        self._build_ui()

    def _build_ui(self) -> None:
        frame = ttk.Frame(self, padding=16)
        frame.pack(fill="both", expand=True)

        rows = [
            ("CSV file", self.csv_var, self._pick_csv),
            ("Artwork folder", self.art_var, self._pick_dir),
            ("Asset folder", self.asset_var, self._pick_dir),
            ("Output folder", self.out_var, self._pick_dir),
        ]

        for idx, (label, var, handler) in enumerate(rows):
            ttk.Label(frame, text=label, width=14).grid(row=idx, column=0, sticky="w", pady=6)
            ttk.Entry(frame, textvariable=var, width=58).grid(row=idx, column=1, padx=8)
            ttk.Button(frame, text="Browse", command=lambda v=var, h=handler: h(v)).grid(row=idx, column=2)

        ttk.Button(frame, text="Run Batch", command=self._run).grid(row=5, column=1, sticky="w", pady=18)
        ttk.Label(frame, textvariable=self.status_var).grid(row=6, column=0, columnspan=3, sticky="w")

    def _pick_csv(self, var: tk.StringVar) -> None:
        path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if path:
            var.set(path)

    def _pick_dir(self, var: tk.StringVar) -> None:
        path = filedialog.askdirectory()
        if path:
            var.set(path)

    def _run(self) -> None:
        try:
            results = run_batch(
                Path(self.csv_var.get()),
                Path(self.art_var.get()),
                Path(self.asset_var.get()),
                Path(self.out_var.get()),
            )
            self.status_var.set(f"Done. Rendered {len(results)} image(s).")
            messagebox.showinfo("Complete", f"Rendered {len(results)} image(s).")
        except Exception as exc:
            self.status_var.set(f"Error: {exc}")
            messagebox.showerror("Error", str(exc))


if __name__ == "__main__":
    App().mainloop()
