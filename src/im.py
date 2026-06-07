import os
import sys
import subprocess
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

class ScriptManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Python 脚本管理器 - 当前目录")
        self.root.geometry("1000x700")

        self.current_dir = os.getcwd()
        self.current_file = None

        top_frame = ttk.Frame(root)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        ttk.Button(top_frame, text="🔄 刷新脚本列表", command=self.load_scripts).pack(side=tk.LEFT)

        main_pane = ttk.PanedWindow(root, orient=tk.HORIZONTAL)
        main_pane.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        left_frame = ttk.LabelFrame(main_pane, text="脚本列表")
        main_pane.add(left_frame, weight=1)

        list_container = ttk.Frame(left_frame)
        list_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.list_canvas = tk.Canvas(list_container)
        scrollbar = ttk.Scrollbar(list_container, orient=tk.VERTICAL, command=self.list_canvas.yview)
        self.script_list_frame = ttk.Frame(self.list_canvas)

        self.script_list_frame.bind(
            "<Configure>",
            lambda e: self.list_canvas.configure(scrollregion=self.list_canvas.bbox("all"))
        )

        self.list_canvas.create_window((0, 0), window=self.script_list_frame, anchor="nw")
        self.list_canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.list_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        right_frame = ttk.LabelFrame(main_pane, text="脚本内容（可编辑保存）")
        main_pane.add(right_frame, weight=3)

        btn_frame = ttk.Frame(right_frame)
        btn_frame.pack(fill=tk.X, padx=5, pady=3)
        ttk.Button(btn_frame, text="💾 保存当前修改", command=self.save_script).pack(side=tk.RIGHT)

        self.text_editor = scrolledtext.ScrolledText(right_frame, font=("Consolas", 10), wrap=tk.WORD)
        self.text_editor.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.load_scripts()

    def load_scripts(self):
        for widget in self.script_list_frame.winfo_children():
            widget.destroy()

        py_files = [f for f in os.listdir(self.current_dir) if f.endswith(".py") and os.path.isfile(f)]
        py_files.sort()

        if not py_files:
            ttk.Label(self.script_list_frame, text="当前目录没有 Python 脚本").grid(row=0, column=0, pady=10)
            return

        for idx, filename in enumerate(py_files):
            ttk.Label(self.script_list_frame, text=filename, width=30, anchor=tk.W).grid(
                row=idx, column=0, padx=5, pady=3
            )

            ttk.Button(
                self.script_list_frame,
                text="▶ 运行",
                command=lambda f=filename: self.run_script(f)
            ).grid(row=idx, column=1, padx=3)

            ttk.Button(
                self.script_list_frame,
                text="✏ 编辑",
                command=lambda f=filename: self.edit_script(f)
            ).grid(row=idx, column=2, padx=3)

    def run_script(self, filename):
        file_path = os.path.join(self.current_dir, filename)
        try:
            if sys.platform == "win32":
                subprocess.Popen(["start", "cmd", "/k", f'"{sys.executable}" "{file_path}"'], shell=True)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", "-a", "Terminal", file_path])
            else:
                subprocess.Popen(["x-terminal-emulator", "-e", sys.executable, file_path])
        except Exception as e:
            messagebox.showerror("运行失败", f"错误：{str(e)}")

    def edit_script(self, filename):
        file_path = os.path.join(self.current_dir, filename)
        self.current_file = file_path

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            self.text_editor.delete(1.0, tk.END)
            self.text_editor.insert(tk.END, content)
            self.root.title(f"脚本管理器 - 编辑：{filename}")
        except Exception as e:
            messagebox.showerror("加载失败", f"错误：{str(e)}")

    def save_script(self):
        if not self.current_file:
            messagebox.showwarning("提示", "请先选择要编辑的脚本")
            return

        content = self.text_editor.get(1.0, tk.END)
        try:
            with open(self.current_file, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("成功", "脚本已保存！")
        except Exception as e:
            messagebox.showerror("保存失败", f"错误：{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ScriptManager(root)
    root.mainloop()