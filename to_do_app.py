import customtkinter as ctk
import sys

# Standardmäßig starten wir im iOS-Hellen Modus
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class TodoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("To-Do App")
        self.geometry("450x600")
        
        # Schließt das Programm sauber, wenn man auf das rote "X" des Fensters klickt
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Dynamischer Hintergrund
        self.configure(fg_color=("#F2F2F7", "#1C1C1E"))

        # Header-Frame für das Zahnrad
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=40, padx=30, fill="x")

        # Titel
        self.header = ctk.CTkLabel(
            self.header_frame, text="Aufgaben", 
            font=("SF Pro Display", 32, "bold"),
            text_color=("#1C1C1E", "#FFFFFF")
        )
        self.header.pack(side="left")

        # Einstellungs-Button (Zahnrad)
        self.settings_btn = ctk.CTkButton(
            self.header_frame, text="⚙", width=40, height=40,
            fg_color="transparent", text_color=("#1C1C1E", "#FFFFFF"),
            font=("Arial", 24), hover_color=("#D1D1D6", "#3A3A3C"),
            command=self.toggle_theme
        )
        self.settings_btn.pack(side="right")

        # Eingabebereich
        self.entry = ctk.CTkEntry(
            self, placeholder_text="Neue Aufgabe...", 
            height=50, corner_radius=12,
            fg_color=("#FFFFFF", "#2C2C2E"), 
            border_width=0,
            text_color=("#000000", "#FFFFFF"),
            placeholder_text_color=("#8E8E93", "#8E8E93"),
            font=("SF Pro Text", 16)
        )
        self.entry.pack(pady=10, padx=20, fill="x")
        self.entry.bind("<Return>", lambda event: self.add_task())

        # Liste
        self.task_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.task_frame.pack(pady=20, padx=20, fill="both", expand=True)

    def toggle_theme(self):
        current = ctk.get_appearance_mode()
        if current == "Light":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

    def add_task(self, text=None):
        task_text = text if text else self.entry.get().strip()
        if not task_text: return

        row = ctk.CTkFrame(self.task_frame, fg_color=("#FFFFFF", "#2C2C2E"), corner_radius=15)
        row.pack(pady=5, fill="x", padx=5)

        task_label = ctk.CTkLabel(
            row, text=task_text, font=("SF Pro Text", 17), anchor="w",
            text_color=("#1C1C1E", "#FFFFFF")
        )
        task_label.pack(side="left", padx=20, fill="x", expand=True)
        task_label.bind("<Button-3>", lambda e: self.edit_task(task_text, row))

        done_btn = ctk.CTkButton(
            row, text="✓", width=35, height=35, corner_radius=18,
            fg_color="#34C759", hover_color="#28a745", command=lambda: row.destroy()
        )
        done_btn.pack(side="right", padx=10)
        self.entry.delete(0, "end")

    def edit_task(self, text, row_to_destroy):
        self.entry.delete(0, "end")
        self.entry.insert(0, text)
        row_to_destroy.destroy()

    def on_closing(self):
        self.destroy()
        sys.exit()

if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()