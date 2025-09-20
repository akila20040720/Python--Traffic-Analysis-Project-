import tkinter as tk

class HistogramApp:
    def __init__(self, hourly_data, junctions, selected_date, on_close_callback):
        self.hourly_data = hourly_data
        self.junctions = junctions
        self.selected_date = selected_date
        self.on_close_callback = on_close_callback  # Callback to call when window is closed
        self.win_width = 1200
        self.win_height = 600
        self.bar_width = 15

    def setup_window(self):
        """Sets up the main Tkinter window with a light background theme."""
        self.root = tk.Tk()
        self.root.title("Histogram")
        self.root.geometry(f"{self.win_width}x{self.win_height}")

        # Set background color
        self.root.configure(bg="#FEFAF6")

        # Create a canvas for drawing
        self.canvas = tk.Canvas(self.root, width=self.win_width, height=self.win_height, bg="#FEFAF6", highlightthickness=0)
        self.canvas.pack()

        # Bind the window close event
        self.root.protocol("WM_DELETE_WINDOW", self.close_window)

    def draw_axes(self):
        """Draws the X and Y axes, including labels."""
        # X-Axis
        self.canvas.create_line(100, 500, 1100, 500, width=2)

        # Y-Axis
        self.canvas.create_line(100, 500, 100, 100, width=2)

        # X-Axis Labels (Hours)
        for i in range(24):
            x = 100 + (i * 40)
            self.canvas.create_text(x + 20, 520, text=f"{i:02}:00", font=("Arial", 8))

        # X-Axis Title
        self.canvas.create_text(600, 550, text="Hours 00:00 to 24:00", font=("Arial", 10, "bold"))

        # Y-Axis Title
        self.canvas.create_text(50, 300, text="Vehicles Per Hour", font=("Arial", 10, "bold"), angle=90)

    def draw_legend(self):
        """Draws the legend for junction colors."""
        legend_x = 120
        legend_y = 130
        for i, junction in enumerate(self.junctions):
            color = self.get_junction_color(i)
            self.canvas.create_rectangle(legend_x, legend_y + i * 20, legend_x + 20, legend_y + i * 20 + 15, fill=color, outline="black")
            self.canvas.create_text(legend_x + 120, legend_y + i * 20 + 8, text=junction, font=("Arial", 10))

    def get_junction_color(self, index):
        """Returns a color for a junction based on its index."""
        colors = ["#A8CD89", "#FF8383"]
        return colors[index % len(colors)]

    def draw_bars(self):
        """Draws the histogram bars for all junctions."""
        max_count = max(max(hourly.values()) for hourly in self.hourly_data.values())
        scale_factor = 350 / max_count if max_count > 0 else 1

        for hour in range(24):
            base_x_start = 100 + (hour * 40)
            for i, junction in enumerate(self.junctions):
                color = self.get_junction_color(i)
                hourly = self.hourly_data[junction]
                count = hourly.get(hour, 0)

                x_start = base_x_start + (i * self.bar_width)
                x_end = x_start + self.bar_width
                y_end = 500 - (count * scale_factor)
                self.canvas.create_rectangle(x_start, 500, x_end, y_end, fill=color, outline="black")

                # Draw count above bar
                self.canvas.create_text((x_start + x_end) / 2, y_end - 10, text=str(count), font=("Arial", 8))

    def display_title(self):
        """Displays the histogram title."""
        self.canvas.create_text(
            self.win_width / 3.5, 50, text=f"Histogram of Vehicle Frequency per Hour ({self.selected_date})",
            font=("Arial", 15, "bold")
        )

    def close_window(self):
        self.root.destroy()
        self.on_close_callback()  # Call the callback function when the window closes

    def run(self):
        try:
            self.setup_window()
            self.display_title()
            self.draw_axes()
            self.draw_legend()
            self.draw_bars()
            self.root.mainloop()

        except Exception as e:
            print(f"Graphics error: {e}")
        finally:
            print("Successfully Ended the program")


