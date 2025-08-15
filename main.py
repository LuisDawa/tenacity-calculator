import tkinter as tk
from tkinter import ttk
import os
import core

class App(tk.Tk):
    def __init__(self):
        super().__init__()
    
        self.title("Tenacity Calculator")

        icon_path = os.path.join(os.path.dirname(__file__), "icon.ico")
        if os.path.exists(icon_path):
            self.iconbitmap(icon_path)

        self.geometry("300x500")
        self.resizable(False, False)
        self.configure(bg="#CACACA")

        self.checkbox_vars_a = list()
        self.checkbox_vars_b = list()
        self.checkbox_vars_c = list()

        self.images = dict()
        self.load_images()

        self.create_widgets()
    
    def load_images(self):
        all_item_names = list(core.GroupA.keys()) + list(core.GroupB.keys()) + list(core.GroupC.keys())
        images_folder = os.path.join(os.path.dirname(__file__), "images")

        for name in all_item_names:
            filename = f"{name}.png"
            path = os.path.join(images_folder, filename)
            if os.path.exists(path):
                self.images[name] = tk.PhotoImage(file=path)

    def create_widgets(self):
        # main frame
        main_frame = ttk.Frame(self, padding=(10,0,10,10))
        main_frame.pack(fill=tk.BOTH, expand=True)
        # credits
        credits_label = ttk.Label(
            main_frame,
            text="by LuisDawa",
            font=("Verdana", 7),
            foreground="grey"
        )
        credits_label.place(relx=1.02, rely=0.0, anchor="ne")
        # columns/groups frames
        columns_frame = ttk.Frame(main_frame)
        columns_frame.pack(fill=tk.X, expand=True)
        columns_frame.grid_columnconfigure(0, weight=1)
        columns_frame.grid_columnconfigure(1, weight=1)
        columns_frame.grid_columnconfigure(2, weight=1)
        self._create_column(columns_frame, "Group A", 0, core.GroupA, self.checkbox_vars_a)
        self._create_column(columns_frame, "Group B", 1, core.GroupB, self.checkbox_vars_b)
        self._create_column(columns_frame, "Group C", 2, core.GroupC, self.checkbox_vars_c)
        # reset button
        reset_button = ttk.Button(
            main_frame,
            text="Clear",
            command=self.reset_checkboxes
        )
        reset_button.pack(pady=(0,5))
        # result
        separator = ttk.Separator(main_frame, orient="horizontal")
        separator.pack(fill="x", pady=5)
        self.result_var = tk.StringVar()
        result_label = ttk.Label(
            main_frame, 
            textvariable=self.result_var, 
            font=("Verdana", 13, "bold"),
            anchor="center"
        )
        result_label.pack(fill="x", pady=0)

    def _create_column(self, parent, title, col_index, group_dict, var_list):
        # column title
        title_label = ttk.Label(parent, text=title, font=("Segoe UI", 12, "bold"), anchor="center")
        title_label.grid(row=0, column=col_index, pady=(0, 5), sticky="ew")
        # checkboxes frame
        col_frame = ttk.Frame(parent)
        col_frame.grid(row=1, column=col_index, padx=5, sticky="n")
        # fill frames with checkboxes
        for name, value in group_dict.items():
            # CHEMTEC_BLIGHT special case (4 times)
            if name == "CHEMTEC_BLIGHT":
                for _ in range(4):
                    self._create_checkbox(col_frame, name, value, var_list)
            else:
                self._create_checkbox(col_frame, name, value, var_list)

    def _create_checkbox(self, parent, name, value, var_list):
        """creates a checkbox paired with its image"""
        var = tk.BooleanVar()
    
        checkbox = ttk.Checkbutton(
            parent,
            image=self.images.get(name),
            variable=var,
            command=self.update_calculation
        )
        checkbox.pack(pady=2)

        var_list.append((var, value))
    
    def reset_checkboxes(self):
        all_vars = self.checkbox_vars_a + self.checkbox_vars_b + self.checkbox_vars_c
        for var, _ in all_vars:
            var.set(False)
        self.update_calculation()

    def update_calculation(self):
        """update result displayed on the window"""
        group_a_values = [value for var, value in self.checkbox_vars_a if var.get()]
        group_b_values = [value for var, value in self.checkbox_vars_b if var.get()]
        group_c_values = [value for var, value in self.checkbox_vars_c if var.get()]

        total_tenacity = core.calculate_total_tenacity(
            group_a_values,
            group_b_values,
            group_c_values
        )

        self.result_var.set(f"Total Tenacity: {total_tenacity:.2%}")


if __name__ == "__main__":
    app = App()
    app.mainloop()
