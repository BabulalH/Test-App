
import tkinter as tk
from tkinter import filedialog, messagebox
import os

class TextConfigApp:

    def __init__(self, root):
        self.root = root
        self.root.title("TXT Log Viewer & Config Converter")
        self.root.geometry("900x600")
        self.root.minsize(650, 400)

        self.current_file = None

        # Header
        header = tk.Frame(root, bg="#202938", height=60)
        header.pack(fill="x")

        tk.Label(
            header,
            text="TXT LOG VIEWER",
            font=("Arial", 17, "bold"),
            bg="#202938",
            fg="white"
        ).pack(side="left", padx=20, pady=15)

        # Toolbar
        toolbar = tk.Frame(root, bg="#eeeeee")
        toolbar.pack(fill="x")

        tk.Button(
            toolbar, text="Open TXT",
            command=self.open_file,
            width=12
        ).pack(side="left", padx=8, pady=8)

        tk.Button(
            toolbar, text="Convert to CONFIG",
            command=self.convert_file,
            width=18
        ).pack(side="left", padx=8)

        tk.Button(
            toolbar, text="Save TXT",
            command=self.save_txt,
            width=12
        ).pack(side="left", padx=8)

        tk.Button(
            toolbar, text="Clear",
            command=self.clear_text,
            width=10
        ).pack(side="left", padx=8)

        # Log viewer
        content = tk.Frame(root)
        content.pack(fill="both", expand=True, padx=10, pady=10)

        self.text_area = tk.Text(
            content,
            wrap="none",
            font=("Consolas", 11),
            bg="#111827",
            fg="#d1d5db",
            insertbackground="white",
            undo=True
        )

        scrollbar_y = tk.Scrollbar(
            content, orient="vertical",
            command=self.text_area.yview
        )

        scrollbar_x = tk.Scrollbar(
            content, orient="horizontal",
            command=self.text_area.xview
        )

        self.text_area.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        scrollbar_y.pack(side="right", fill="y")
        scrollbar_x.pack(side="bottom", fill="x")
        self.text_area.pack(fill="both", expand=True)

        # Status bar
        self.status = tk.Label(
            root,
            text="Ready | No file selected",
            anchor="w",
            bg="#202938",
            fg="white",
            padx=10
        )
        self.status.pack(fill="x", side="bottom")

    def open_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8-sig") as file:
                content = file.read()

            self.text_area.delete("1.0", tk.END)
            self.text_area.insert(tk.END, content)

            self.current_file = file_path
            self.update_status()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def convert_file(self):
        content = self.text_area.get("1.0", "end-1c")

        if not content.strip():
            messagebox.showwarning("Warning", "No content to convert!")
            return

        output_path = filedialog.asksaveasfilename(
            defaultextension=".config",
            filetypes=[
                ("Config Files", "*.config"),
                ("All Files", "*.*")
            ],
            initialfile="output.config"
        )

        if not output_path:
            return

        try:
            with open(output_path, "w", encoding="utf-8") as file:
                file.write(content)

            messagebox.showinfo(
                "Success",
                f"CONFIG file created successfully!\n{output_path}"
            )

            self.status.config(text=f"Converted: {os.path.basename(output_path)}")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def save_txt(self):
        output_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if not output_path:
            return

        try:
            with open(output_path, "w", encoding="utf-8") as file:
                file.write(self.text_area.get("1.0", "end-1c"))

            messagebox.showinfo("Success", "TXT file saved!")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear_text(self):
        self.text_area.delete("1.0", tk.END)
        self.current_file = None
        self.status.config(text="Ready | Cleared")

    def update_status(self):
        content = self.text_area.get("1.0", "end-1c")
        lines = len(content.splitlines())

        filename = os.path.basename(self.current_file)

        self.status.config(
            text=f"File: {filename} | Lines: {lines}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = TextConfigApp(root)
    root.mainloop()
