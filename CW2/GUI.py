
import tkinter as tk
from tkinter import ttk, filedialog, messagebox


class ChessAnalyticsGUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("F21SC - Chess Game Analytics")
        self.geometry("950x650")
        self.minsize(800, 550)

        # Shared dataset
        self.datafile = tk.StringVar()

        # Preprocessing inputs
        self.raw_file = tk.StringVar()
        self.output_file = tk.StringVar()

        # Analysis inputs
        self.opening_tc = tk.StringVar(value="All")
        self.min_rating = tk.StringVar()
        self.max_rating = tk.StringVar()
        self.top10_tc = tk.StringVar(value="blitz")
        self.player = tk.StringVar()
        self.metric = tk.StringVar(value="time-formats")

        self.status = tk.StringVar(value="Ready")

        self.build_gui()

    def build_gui(self):
        main = ttk.Frame(self, padding=16)
        main.pack(fill="both", expand=True)

        ttk.Label(
            main,
            text="Chess Game Analytics",
            font=("Arial", 22, "bold")
        ).pack(anchor="w")

        ttk.Label(
            main,
            text="F21SC Coursework 2 - Lichess Data Analysis"
        ).pack(anchor="w", pady=(0, 15))

        # Shared processed dataset selector
        self.file_field(
            main,
            "Processed dataset",
            self.datafile,
            self.choose_datafile
        )

        # Main navigation
        notebook = ttk.Notebook(main)
        notebook.pack(fill="both", expand=True, pady=15)

        self.preprocess_tab = ttk.Frame(notebook, padding=20)
        self.openings_tab = ttk.Frame(notebook, padding=20)
        self.top10_tab = ttk.Frame(notebook, padding=20)
        self.similarity_tab = ttk.Frame(notebook, padding=20)

        notebook.add(self.preprocess_tab, text="Preprocessing")
        notebook.add(self.openings_tab, text="Opening Popularity")
        notebook.add(self.top10_tab, text="Most Improved")
        notebook.add(self.similarity_tab, text="Player Similarity")

        self.build_preprocessing()
        self.build_openings()
        self.build_top10()
        self.build_similarity()

        ttk.Separator(main).pack(fill="x")

        ttk.Label(
            main,
            textvariable=self.status
        ).pack(anchor="w", pady=(10, 0))

    # Reusable file selection field
    def file_field(self, parent, label, variable, command):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=8)

        ttk.Label(frame, text=label).pack(anchor="w")

        row = ttk.Frame(frame)
        row.pack(fill="x", pady=4)

        ttk.Entry(
            row,
            textvariable=variable,
            state="readonly"
        ).pack(side="left", fill="x", expand=True, padx=(0, 8))

        ttk.Button(
            row,
            text="Browse...",
            command=command
        ).pack(side="right")

    def choose_datafile(self):
        path = filedialog.askopenfilename(
            title="Select processed dataset",
            filetypes=[
                ("SQLite databases", "*.sqlite3 *.sqlite *.db"),
                ("All files", "*.*")
            ]
        )

        if path:
            self.datafile.set(path)
            self.player.set("")
            self.player_dropdown.configure(
                values=[], state="disabled"
            )
            self.status.set("Dataset selected: " + path)

            # TODO: Load player names from the dataset.
            # Then call set_available_players(names).

    def choose_raw_file(self):
        path = filedialog.askopenfilename(
            title="Select compressed PGN dataset",
            filetypes=[
                ("Zstandard files", "*.zst"),
                ("All files", "*.*")
            ]
        )
        if path:
            self.raw_file.set(path)

    def choose_output_file(self):
        path = filedialog.asksaveasfilename(
            title="Save processed dataset",
            defaultextension=".sqlite3",
            filetypes=[
                ("SQLite database", "*.sqlite3")
            ]
        )
        if path:
            self.output_file.set(path)

    # Tab 1: Preprocessing
    def build_preprocessing(self):
        tab = self.preprocess_tab

        ttk.Label(
            tab,
            text="Data Preprocessing",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 10))

        self.file_field(
            tab, "Raw chess dataset (.zst)",
            self.raw_file, self.choose_raw_file
        )

        self.file_field(
            tab, "Output processed file",
            self.output_file, self.choose_output_file
        )

        ttk.Button(
            tab,
            text="Start Preprocessing",
            command=self.run_preprocessing
        ).pack(anchor="w", pady=15)

    # Tab 2: Opening Popularity
    def build_openings(self):
        tab = self.openings_tab

        ttk.Label(
            tab,
            text="Opening Popularity",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 15))

        ttk.Label(tab, text="Time Control").pack(anchor="w")

        ttk.Combobox(
            tab,
            textvariable=self.opening_tc,
            values=["All", "bullet", "blitz", "rapid"],
            state="readonly"
        ).pack(anchor="w", pady=5)

        ttk.Label(tab, text="Minimum Game Rating").pack(
            anchor="w", pady=(10, 0)
        )
        ttk.Entry(
            tab, textvariable=self.min_rating
        ).pack(anchor="w", pady=5)

        ttk.Label(tab, text="Maximum Game Rating").pack(
            anchor="w", pady=(10, 0)
        )
        ttk.Entry(
            tab, textvariable=self.max_rating
        ).pack(anchor="w", pady=5)

        ttk.Button(
            tab,
            text="Generate Popularity Chart",
            command=self.run_openings
        ).pack(anchor="w", pady=20)

    # Tab 3: Most Improved Players
    def build_top10(self):
        tab = self.top10_tab

        ttk.Label(
            tab,
            text="10 Most Improved Players",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 15))

        ttk.Label(tab, text="Time Control").pack(anchor="w")

        ttk.Combobox(
            tab,
            textvariable=self.top10_tc,
            values=["bullet", "blitz", "rapid"],
            state="readonly"
        ).pack(anchor="w", pady=5)

        ttk.Button(
            tab,
            text="Show Top 10 Players",
            command=self.run_top10
        ).pack(anchor="w", pady=20)

    # Tab 4: Player Similarity
    def build_similarity(self):
        tab = self.similarity_tab

        ttk.Label(
            tab,
            text="Player Similarity",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 15))

        ttk.Label(tab, text="Select Player").pack(anchor="w")

        # Disabled until actual player names are loaded.
        self.player_dropdown = ttk.Combobox(
            tab,
            textvariable=self.player,
            state="disabled"
        )
        self.player_dropdown.pack(anchor="w", pady=5)

        ttk.Label(
            tab,
            text="Similarity Metric"
        ).pack(anchor="w", pady=(15, 5))

        ttk.Radiobutton(
            tab,
            text="Time Format Preferences",
            variable=self.metric,
            value="time-formats"
        ).pack(anchor="w")

        ttk.Radiobutton(
            tab,
            text="Favourite Openings as Black",
            variable=self.metric,
            value="black-openings"
        ).pack(anchor="w", pady=5)

        ttk.Button(
            tab,
            text="Find Similar Players",
            command=self.run_similarity
        ).pack(anchor="w", pady=20)

    def set_available_players(self, names):
        """Use this when the database reader is implemented."""
        valid_names = sorted(set(names), key=str.casefold)
        self.player.set("")
        self.player_dropdown.configure(
            values=valid_names,
            state="readonly" if valid_names else "disabled"
        )

    def require_dataset(self):
        if not self.datafile.get():
            messagebox.showerror(
                "Missing dataset",
                "Please select a processed dataset first."
            )
            return False
        return True

    def not_connected(self, feature):
        self.status.set(feature + " - backend not connected")
        messagebox.showinfo(
            "GUI Skeleton",
            feature + " will be connected to the analysis code."
        )

    # Backend integration points
    def run_preprocessing(self):
        if not self.raw_file.get() or not self.output_file.get():
            messagebox.showerror(
                "Missing files",
                "Please select an input and output file."
            )
            return

        self.not_connected("Data preprocessing")

    def run_openings(self):
        if not self.require_dataset():
            return

        try:
            low = (
                int(self.min_rating.get())
                if self.min_rating.get().strip() else None
            )
            high = (
                int(self.max_rating.get())
                if self.max_rating.get().strip() else None
            )
        except ValueError:
            messagebox.showerror(
                "Invalid rating",
                "Rating limits must be integers."
            )
            return

        if low is not None and high is not None and low > high:
            messagebox.showerror(
                "Invalid range",
                "Minimum rating cannot exceed maximum rating."
            )
            return

        self.not_connected("Opening popularity")

    def run_top10(self):
        if self.require_dataset():
            self.not_connected("Most improved players")

    def run_similarity(self):
        if not self.require_dataset():
            return

        if not self.player.get():
            messagebox.showerror(
                "Missing player",
                "Please select a player from the dataset."
            )
            return

        self.not_connected("Player similarity")


def launch_gui():
    app = ChessAnalyticsGUI()
    app.mainloop()


if __name__ == "__main__":
    launch_gui()
