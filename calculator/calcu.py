import tkinter as tk
from tkinter import messagebox
class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        self.expression = ""
        self.entry = tk.Entry(root, font=("Arial", 18), bd=5, relief="ridge", justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=8)
        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
        ]
        for (text, row, col) in buttons:
            tk.Button(root, text=text, width=5, height=2, font=("Arial", 14),
                      command=lambda t=text: self.on_button_click(t)).grid(row=row, column=col, padx=5, pady=5)
        tk.Button(root, text="C", width=22, height=2, font=("Arial", 14), bg="red", fg="white",
                  command=self.clear).grid(row=5, column=0, columnspan=4, padx=5, pady=5)
    def on_button_click(self, char):
        """Handles button presses."""
        if char == "=":
            self.calculate()
        else:
            self.expression += str(char)
            self.update_entry()
    def calculate(self):
        """Evaluates the expression."""
        try:
            result = str(eval(self.expression))
            self.expression = result
            self.update_entry()
        except ZeroDivisionError:
            messagebox.showerror("Error", "Division by zero is not allowed")
            self.clear()
        except Exception:
            messagebox.showerror("Error", "Invalid input")
            self.clear()
    def update_entry(self):
        """Updates the entry field with the current expression."""
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, self.expression)
    def clear(self):
        """Clears the calculator display."""
        self.expression = ""
        self.update_entry()
if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
