import tkinter as tk
from tkinter import ttk

try:
    from .input_utils import parse_number
    from .operations import calculate, format_number
    from .scientific import evaluate_scientific_expression
    from .symbolic import evaluate_symbolic_expression
except ImportError:
    from input_utils import parse_number
    from operations import calculate, format_number
    from scientific import evaluate_scientific_expression
    from symbolic import evaluate_symbolic_expression


def append_token(current_value: str, token: str) -> str:
    return f"{current_value}{token}"


def backspace_text(current_value: str) -> str:
    return current_value[:-1]


def evaluate_expression(first_raw: str, second_raw: str, operation: str) -> str:
    first_number = parse_number(first_raw)
    second_number = parse_number(second_raw)
    result = calculate(first_number, second_number, operation)
    return (
        f"{format_number(first_number)} {operation} "
        f"{format_number(second_number)} = {format_number(result)}"
    )


def evaluate_symbolic_display(expression_raw: str) -> tuple[str, str]:
    exact_result, approximate_result = evaluate_symbolic_expression(expression_raw)
    return f"{expression_raw.strip()} = {exact_result}", approximate_result


def evaluate_scientific_display(task: str, expression_raw: str, start_raw: str, end_raw: str) -> tuple[str, str]:
    start_value = float(parse_number(start_raw))
    end_value = float(parse_number(end_raw))
    return evaluate_scientific_expression(task, expression_raw.strip(), start_value, end_value)


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("940x620")
        self.root.minsize(900, 560)
        self.root.configure(bg="#f4efe6")

        self.first_number_var = tk.StringVar()
        self.second_number_var = tk.StringVar()
        self.operation_var = tk.StringVar(value="+")
        self.mode_var = tk.StringVar(value="Basic")
        self.scientific_task_var = tk.StringVar(value="Integrate")
        self.expression_var = tk.StringVar()
        self.result_var = tk.StringVar(value="Enter values and click Calculate.")
        self.approximation_var = tk.StringVar()
        self.error_var = tk.StringVar()
        self.active_input_var = self.first_number_var
        self.history: list[str] = []
        self.swap_button: ttk.Button | None = None
        self.keypad: ttk.Frame | None = None

        self.configure_styles()
        self.build_ui()

    def configure_styles(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("App.TFrame", background="#f4efe6")
        style.configure("Card.TFrame", background="#fffaf2", relief="flat")
        style.configure("Heading.TLabel", background="#f4efe6", foreground="#1f2a36", font=("Segoe UI", 22, "bold"))
        style.configure("Sub.TLabel", background="#f4efe6", foreground="#5a6470", font=("Segoe UI", 10))
        style.configure("Label.TLabel", background="#fffaf2", foreground="#22313f", font=("Segoe UI", 10, "bold"))
        style.configure("ResultLabel.TLabel", background="#fffaf2", foreground="#0f2740", font=("Consolas", 12))
        style.configure("Hint.TLabel", background="#fffaf2", foreground="#5b6370", font=("Segoe UI", 9))
        style.configure("Calc.TButton", font=("Segoe UI", 11, "bold"), padding=(12, 10))
        style.configure("Soft.TButton", font=("Segoe UI", 10), padding=(10, 9))
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), padding=(12, 10))
        style.map("Accent.TButton", background=[("active", "#c85e2e"), ("!disabled", "#dd6b38")], foreground=[("!disabled", "white")])

    def build_ui(self) -> None:
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        app = ttk.Frame(self.root, padding=18, style="App.TFrame")
        app.grid(sticky="nsew")
        app.columnconfigure(0, weight=3)
        app.columnconfigure(1, weight=2)
        app.rowconfigure(1, weight=1)

        header = ttk.Frame(app, style="App.TFrame")
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 16))
        header.columnconfigure(0, weight=1)

        ttk.Label(header, text="Desktop Calculator", style="Heading.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(
            header,
            text="Basic arithmetic, symbolic expressions, and numerical scientific tools such as integration and root finding.",
            style="Sub.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 0))

        self.build_editor_panel(app)
        self.build_history_panel(app)

        self.root.bind("<Return>", self.calculate_result)

    def build_editor_panel(self, parent: ttk.Frame) -> None:
        panel = ttk.Frame(parent, padding=18, style="Card.TFrame")
        panel.grid(row=1, column=0, sticky="nsew", padx=(0, 10))
        panel.columnconfigure(1, weight=1)
        panel.rowconfigure(10, weight=1)

        ttk.Label(panel, text="Mode", style="Label.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 8))
        mode_box = ttk.Combobox(
            panel,
            textvariable=self.mode_var,
            values=("Basic", "Expression", "Scientific"),
            state="readonly",
            font=("Segoe UI", 11),
        )
        mode_box.grid(row=0, column=1, sticky="ew", pady=(0, 8))
        mode_box.bind("<<ComboboxSelected>>", self.on_mode_change)

        self.first_label = ttk.Label(panel, text="First number", style="Label.TLabel")
        self.first_label.grid(row=1, column=0, sticky="w", pady=(0, 8))
        self.first_entry = ttk.Entry(panel, textvariable=self.first_number_var, font=("Consolas", 12))
        self.first_entry.grid(row=1, column=1, sticky="ew", pady=(0, 8))
        self.first_entry.bind("<FocusIn>", lambda _event: self.set_active_input(self.first_number_var))

        self.second_label = ttk.Label(panel, text="Second number", style="Label.TLabel")
        self.second_label.grid(row=2, column=0, sticky="w", pady=8)
        self.second_entry = ttk.Entry(panel, textvariable=self.second_number_var, font=("Consolas", 12))
        self.second_entry.grid(row=2, column=1, sticky="ew", pady=8)
        self.second_entry.bind("<FocusIn>", lambda _event: self.set_active_input(self.second_number_var))

        self.operation_label = ttk.Label(panel, text="Operation", style="Label.TLabel")
        self.operation_label.grid(row=3, column=0, sticky="w", pady=8)
        self.operation_box = ttk.Combobox(
            panel,
            textvariable=self.operation_var,
            values=("+", "-", "*", "/", "^"),
            state="readonly",
            font=("Segoe UI", 11),
        )
        self.operation_box.grid(row=3, column=1, sticky="ew", pady=8)

        self.expression_label = ttk.Label(panel, text="Expression", style="Label.TLabel")
        self.expression_entry = ttk.Entry(panel, textvariable=self.expression_var, font=("Consolas", 12))
        self.expression_entry.bind("<FocusIn>", lambda _event: self.set_active_input(self.expression_var))

        self.scientific_task_label = ttk.Label(panel, text="Scientific task", style="Label.TLabel")
        self.scientific_task_box = ttk.Combobox(
            panel,
            textvariable=self.scientific_task_var,
            values=("Integrate", "Root"),
            state="readonly",
            font=("Segoe UI", 11),
        )

        button_row = ttk.Frame(panel, style="Card.TFrame")
        button_row.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(14, 8))
        button_row.columnconfigure((0, 1, 2), weight=1)

        ttk.Button(button_row, text="Calculate", style="Accent.TButton", command=self.calculate_result).grid(
            row=0, column=0, sticky="ew", padx=(0, 6)
        )
        self.swap_button = ttk.Button(button_row, text="Swap", style="Soft.TButton", command=self.swap_numbers)
        self.swap_button.grid(row=0, column=1, sticky="ew", padx=6)
        ttk.Button(button_row, text="Clear All", style="Soft.TButton", command=self.clear_fields).grid(
            row=0, column=2, sticky="ew", padx=(6, 0)
        )

        ttk.Label(panel, text="Result", style="Label.TLabel").grid(row=6, column=0, sticky="nw", pady=(14, 6))
        ttk.Label(
            panel,
            textvariable=self.result_var,
            style="ResultLabel.TLabel",
            wraplength=420,
            justify="left",
        ).grid(row=6, column=1, sticky="w", pady=(14, 6))

        self.approximation_label = ttk.Label(panel, text="Approximation", style="Label.TLabel")
        self.approximation_value_label = ttk.Label(
            panel,
            textvariable=self.approximation_var,
            style="ResultLabel.TLabel",
            wraplength=420,
            justify="left",
        )

        ttk.Label(
            panel,
            textvariable=self.error_var,
            background="#fffaf2",
            foreground="#b00020",
            wraplength=420,
            justify="left",
            font=("Segoe UI", 10, "bold"),
        ).grid(row=8, column=0, columnspan=2, sticky="w", pady=(4, 8))

        ttk.Label(
            panel,
            text="Tip: Expression mode supports sqrt, ln, log, sin, cos, pi, e, and ^. Scientific mode uses x for numerical tools.",
            style="Hint.TLabel",
            wraplength=520,
            justify="left",
        ).grid(row=9, column=0, columnspan=2, sticky="w", pady=(6, 10))

        self.build_keypad(panel)
        self.on_mode_change()
        self.first_entry.focus()

    def build_keypad(self, parent: ttk.Frame) -> None:
        self.keypad = ttk.Frame(parent, style="Card.TFrame")
        self.keypad.grid(row=7, column=0, columnspan=2, sticky="nsew", pady=(8, 0))
        self.render_keypad()

    def get_keypad_layout(self) -> tuple[list[tuple[str, str]], int]:
        mode = self.mode_var.get()

        if mode == "Basic":
            return [
                ("7", "7"), ("8", "8"), ("9", "9"), ("j", "j"),
                ("4", "4"), ("5", "5"), ("6", "6"), ("e", "e"),
                ("1", "1"), ("2", "2"), ("3", "3"), (".", "."),
                ("0", "0"), ("00", "00"),
            ], 4

        if mode == "Expression":
            return [
                ("7", "7"), ("8", "8"), ("9", "9"), ("(", "("),
                ("4", "4"), ("5", "5"), ("6", "6"), (")", ")"),
                ("1", "1"), ("2", "2"), ("3", "3"), ("^", "^"),
                ("0", "0"), (".", "."), ("pi", "pi"), ("e", "e"),
                ("sqrt(", "sqrt("), ("ln(", "ln("), ("log(", "log("), ("exp(", "exp("),
                ("sin(", "sin("), ("cos(", "cos("), ("tan(", "tan("), ("I", "I"),
            ], 4

        return [
            ("x", "x"), ("(", "("), (")", ")"), ("^", "^"),
            ("7", "7"), ("8", "8"), ("9", "9"), (".", "."),
            ("4", "4"), ("5", "5"), ("6", "6"), ("pi", "pi"),
            ("1", "1"), ("2", "2"), ("3", "3"), ("e", "e"),
            ("0", "0"), ("sqrt(", "sqrt("), ("log(", "log("), ("sin(", "sin("),
            ("cos(", "cos("), ("tan(", "tan("), ("exp(", "exp("), ("x**2", "x**2"),
        ], 4

    def render_keypad(self) -> None:
        if self.keypad is None:
            return

        for child in self.keypad.winfo_children():
            child.destroy()

        buttons, columns = self.get_keypad_layout()
        for column in range(columns):
            self.keypad.columnconfigure(column, weight=1)

        for index, (label, token) in enumerate(buttons):
            row = index // columns
            column = index % columns
            ttk.Button(
                self.keypad,
                text=label,
                style="Calc.TButton",
                command=lambda current_token=token: self.insert_token(current_token),
            ).grid(row=row, column=column, sticky="ew", padx=4, pady=4)

        footer_row = (len(buttons) + columns - 1) // columns
        ttk.Button(self.keypad, text="Backspace", style="Soft.TButton", command=self.backspace_active_input).grid(
            row=footer_row, column=0, columnspan=2, sticky="ew", padx=4, pady=(8, 4)
        )
        ttk.Button(self.keypad, text="Use Result", style="Soft.TButton", command=self.copy_result_to_active_input).grid(
            row=footer_row, column=2, columnspan=2, sticky="ew", padx=4, pady=(8, 4)
        )

    def build_history_panel(self, parent: ttk.Frame) -> None:
        panel = ttk.Frame(parent, padding=18, style="Card.TFrame")
        panel.grid(row=1, column=1, sticky="nsew")
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(1, weight=1)

        ttk.Label(panel, text="History", style="Label.TLabel").grid(row=0, column=0, sticky="w")

        history_frame = ttk.Frame(panel, style="Card.TFrame")
        history_frame.grid(row=1, column=0, sticky="nsew", pady=(10, 10))
        history_frame.columnconfigure(0, weight=1)
        history_frame.rowconfigure(0, weight=1)

        self.history_listbox = tk.Listbox(
            history_frame,
            font=("Consolas", 10),
            bg="#fff7ea",
            fg="#243240",
            selectbackground="#dd6b38",
            selectforeground="white",
            borderwidth=0,
            highlightthickness=0,
        )
        self.history_listbox.grid(row=0, column=0, sticky="nsew")
        self.history_listbox.bind("<Double-Button-1>", self.use_selected_history)

        scrollbar = ttk.Scrollbar(history_frame, orient="vertical", command=self.history_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.history_listbox.configure(yscrollcommand=scrollbar.set)

        action_row = ttk.Frame(panel, style="Card.TFrame")
        action_row.grid(row=2, column=0, sticky="ew")
        action_row.columnconfigure((0, 1), weight=1)

        ttk.Button(action_row, text="Use Selected", style="Soft.TButton", command=self.use_selected_history).grid(
            row=0, column=0, sticky="ew", padx=(0, 6)
        )
        ttk.Button(action_row, text="Clear History", style="Soft.TButton", command=self.clear_history).grid(
            row=0, column=1, sticky="ew", padx=(6, 0)
        )

        ttk.Label(
            panel,
            text="Double-click a history row to copy its result into the active input field.",
            style="Hint.TLabel",
            wraplength=280,
            justify="left",
        ).grid(row=3, column=0, sticky="w", pady=(10, 0))

    def set_active_input(self, variable: tk.StringVar) -> None:
        self.active_input_var = variable

    def insert_token(self, token: str) -> None:
        current_value = self.active_input_var.get()
        self.active_input_var.set(append_token(current_value, token))

    def insert_i_as_j(self) -> None:
        self.insert_token("I" if self.mode_var.get() == "Expression" else "j")

    def backspace_active_input(self) -> None:
        current_value = self.active_input_var.get()
        self.active_input_var.set(backspace_text(current_value))

    def copy_result_to_active_input(self) -> None:
        result_text = self.result_var.get()
        if " = " not in result_text:
            return
        self.active_input_var.set(result_text.split(" = ", maxsplit=1)[1])

    def on_mode_change(self, event=None) -> None:
        del event

        mode = self.mode_var.get()
        is_expression_mode = mode == "Expression"
        is_scientific_mode = mode == "Scientific"
        is_basic_mode = mode == "Basic"

        if is_expression_mode or is_scientific_mode:
            self.expression_label.grid(row=4, column=0, sticky="w", pady=8)
            self.expression_entry.grid(row=4, column=1, sticky="ew", pady=8)
            self.first_label.grid_remove()
            self.operation_label.grid_remove()
            self.operation_box.grid_remove()

            if is_expression_mode:
                self.first_entry.grid_remove()
                self.second_label.grid_remove()
                self.second_entry.grid_remove()
                self.scientific_task_label.grid_remove()
                self.scientific_task_box.grid_remove()
                self.expression_entry.focus()
                self.active_input_var = self.expression_var
            else:
                self.first_label.configure(text="Start")
                self.second_label.configure(text="End")
                self.first_label.grid()
                self.first_entry.grid()
                self.second_label.grid()
                self.second_entry.grid()
                self.scientific_task_label.grid(row=3, column=0, sticky="w", pady=8)
                self.scientific_task_box.grid(row=3, column=1, sticky="ew", pady=8)
                self.expression_entry.focus()
                self.active_input_var = self.expression_var
        else:
            self.expression_label.grid_remove()
            self.expression_entry.grid_remove()
            self.scientific_task_label.grid_remove()
            self.scientific_task_box.grid_remove()
            self.first_label.configure(text="First number")
            self.second_label.configure(text="Second number")
            self.first_label.grid()
            self.first_entry.grid()
            self.second_label.grid()
            self.second_entry.grid()
            self.operation_label.grid()
            self.operation_box.grid()
            self.first_entry.focus()
            self.active_input_var = self.first_number_var

        if self.swap_button is not None:
            swap_state = "normal" if is_basic_mode else "disabled"
            self.swap_button.configure(state=swap_state)

        self.update_approximation_visibility(is_expression_mode or is_scientific_mode)
        self.render_keypad()

    def update_approximation_visibility(self, should_show: bool) -> None:
        if should_show:
            self.approximation_label.grid(row=7, column=0, sticky="nw", pady=(6, 6))
            self.approximation_value_label.grid(row=7, column=1, sticky="w", pady=(6, 6))
        else:
            self.approximation_label.grid_remove()
            self.approximation_value_label.grid_remove()
            self.approximation_var.set("")

    def swap_numbers(self) -> None:
        first_value = self.first_number_var.get()
        second_value = self.second_number_var.get()
        self.first_number_var.set(second_value)
        self.second_number_var.set(first_value)

    def add_to_history(self, expression: str) -> None:
        self.history.append(expression)
        self.history_listbox.insert(tk.END, expression)
        self.history_listbox.yview_moveto(1)

    def clear_history(self) -> None:
        self.history.clear()
        self.history_listbox.delete(0, tk.END)

    def use_selected_history(self, event=None) -> None:
        del event

        selection = self.history_listbox.curselection()
        if not selection:
            return

        selected_value = self.history_listbox.get(selection[0])
        if " = " not in selected_value:
            return

        self.active_input_var.set(selected_value.split(" = ", maxsplit=1)[1])

    def clear_fields(self) -> None:
        self.first_number_var.set("")
        self.second_number_var.set("")
        self.operation_var.set("+")
        self.expression_var.set("")
        self.result_var.set("Enter values and click Calculate.")
        self.approximation_var.set("")
        self.error_var.set("")
        self.active_input_var = self.first_number_var

    def calculate_result(self, event=None) -> None:
        del event
        self.error_var.set("")

        try:
            if self.mode_var.get() == "Expression":
                expression, approximation = evaluate_symbolic_display(self.expression_var.get())
                self.approximation_var.set(approximation)
            elif self.mode_var.get() == "Scientific":
                expression, approximation = evaluate_scientific_display(
                    self.scientific_task_var.get(),
                    self.expression_var.get(),
                    self.first_number_var.get(),
                    self.second_number_var.get(),
                )
                self.approximation_var.set(approximation)
            else:
                expression = evaluate_expression(
                    self.first_number_var.get(),
                    self.second_number_var.get(),
                    self.operation_var.get(),
                )
                approximation = ""
                self.approximation_var.set("")
        except (RuntimeError, ValueError, ZeroDivisionError, OverflowError) as error:
            self.result_var.set("No result.")
            self.approximation_var.set("")
            self.error_var.set(str(error))
            return
        except Exception as error:
            self.result_var.set("No result.")
            self.approximation_var.set("")
            self.error_var.set(f"Unexpected error: {error}")
            return

        self.result_var.set(expression)
        history_item = expression if not approximation else f"{expression}  |  approx: {approximation}"
        self.add_to_history(history_item)


def main() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
