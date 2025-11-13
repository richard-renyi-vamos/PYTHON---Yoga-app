import tkinter as tk
from tkinter import messagebox
import time

# --- YOGA POSE DATA ---
# Dictionary containing pose details: description, recommended duration (in seconds), and a focus tip.
YOGA_POSES = {
    "Mountain Pose (Tadasana)": {
        "description": "Stand tall with the feet together and the arms resting alongside the body. Root down through all four corners of the feet and engage the leg muscles. Draw the tailbone slightly down.",
        "duration": 45, 
        "focus_tip": "Imagine a string pulling the crown of your head towards the sky. Feel grounded."
    },
    "Downward-Facing Dog (Adho Mukha Svanasana)": {
        "description": "Start on hands and knees. Spread the fingers wide. Tuck the toes and lift the hips up and back, forming an inverted 'V' shape. Keep a slight bend in the knees if hamstrings are tight.",
        "duration": 60,
        "focus_tip": "Keep your neck relaxed and breathe deeply. Press firmly into your palms."
    },
    "Tree Pose (Vrksasana)": {
        "description": "Shift weight to one foot. Place the sole of the opposite foot on the inner thigh or calf (avoid the knee joint). Bring hands to prayer at the heart or extend them overhead.",
        "duration": 30,
        "focus_tip": "Find a non-moving spot (Drishti) to focus your gaze for balance."
    },
    "Warrior II (Virabhadrasana II)": {
        "description": "Step feet wide. Turn right foot out 90 degrees and left foot in slightly. Bend the right knee over the ankle. Extend arms parallel to the floor, gazing over the right fingertips.",
        "duration": 40,
        "focus_tip": "Engage the core and maintain length through both sides of the torso."
    }
}

class YogaApp:
    def __init__(self, master):
        self.master = master
        master.title("Python Yoga & Wellness Guide")
        master.geometry("800x600")

        # Configuration for modern look
        self.primary_color = "#38761D"  # Deep Green (Nature/Wellness)
        self.secondary_color = "#D9EAD3" # Light Green/Cream
        self.font_main = ("Helvetica", 16)
        self.font_title = ("Helvetica", 24, "bold")
        self.font_timer = ("Helvetica", 48, "bold")

        # Timer state variables
        self.current_pose = None
        self.time_left = 0
        self.timer_running = False
        self.timer_id = None

        # --- Main Layout Frames ---
        
        # Configure grid weights to ensure resizing is handled well
        master.grid_columnconfigure(0, weight=1)
        master.grid_columnconfigure(1, weight=3)
        master.grid_rowconfigure(0, weight=1)

        # Left Frame: Pose Selection
        self.selection_frame = tk.Frame(master, bg=self.secondary_color, padx=10, pady=10)
        self.selection_frame.grid(row=0, column=0, sticky="nsew")
        self.selection_frame.grid_rowconfigure(1, weight=1)

        # Right Frame: Details and Timer
        self.detail_frame = tk.Frame(master, bg="white", padx=20, pady=20)
        self.detail_frame.grid(row=0, column=1, sticky="nsew")
        self.detail_frame.grid_rowconfigure(1, weight=1)


        # --- Selection Frame Content ---
        tk.Label(self.selection_frame, text="Select Asana", font=self.font_main, 
                 bg=self.secondary_color, fg=self.primary_color).pack(pady=10)

        self.pose_listbox = tk.Listbox(self.selection_frame, font=("Helvetica", 14), 
                                       bg="white", fg="black", selectbackground=self.primary_color, 
                                       selectforeground="white", borderwidth=0, relief="flat")
        
        for pose in YOGA_POSES:
            self.pose_listbox.insert(tk.END, pose)
        
        self.pose_listbox.bind('<<ListboxSelect>>', self.show_pose_details)
        self.pose_listbox.pack(fill="both", expand=True, padx=5, pady=5)


        # --- Detail Frame Content ---

        # 1. Pose Title
        self.title_label = tk.Label(self.detail_frame, text="Welcome, Richard", font=self.font_title, bg="white", fg=self.primary_color)
        self.title_label.pack(pady=(10, 5))

        # 2. Description
        self.desc_label = tk.Label(self.detail_frame, 
                                   text="Select a pose from the left to begin your practice.", 
                                   font=self.font_main, bg="white", justify=tk.LEFT, wraplength=450)
        self.desc_label.pack(pady=10)

        # 3. Focus Tip
        self.focus_label = tk.Label(self.detail_frame, 
                                    text="", 
                                    font=("Helvetica", 14, "italic"), bg="white", fg="#555555", justify=tk.LEFT, wraplength=450)
        self.focus_label.pack(pady=10)


        # 4. Timer Display
        self.timer_label = tk.Label(self.detail_frame, text="--:--", font=self.font_timer, bg="white", fg=self.primary_color)
        self.timer_label.pack(pady=30)
        
        # 5. Control Button
        self.start_button = tk.Button(self.detail_frame, text="Start Pose Timer", command=self.start_timer, 
                                      font=("Helvetica", 18, "bold"), bg=self.primary_color, fg="white", 
                                      relief="raised", padx=15, pady=8, state=tk.DISABLED)
        self.start_button.pack(pady=20)

    # --- Methods ---

    def show_pose_details(self, event):
        """Displays details of the selected pose and enables the timer button."""
        selected_index = self.pose_listbox.curselection()
        if not selected_index:
            return

        pose_name = self.pose_listbox.get(selected_index[0])
        self.current_pose = pose_name
        data = YOGA_POSES[pose_name]

        # Stop any existing timer before loading new details
        self.stop_timer()

        self.title_label.config(text=pose_name)
        self.desc_label.config(text=data["description"])
        self.focus_label.config(text=f"*** Focus Tip: {data['focus_tip']} ***")
        
        # Update timer display with new pose duration
        minutes = data["duration"] // 60
        seconds = data["duration"] % 60
        self.timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
        
        self.start_button.config(state=tk.NORMAL, text="Start Pose Timer")
        self.time_left = data["duration"]
        self.timer_running = False

    def start_timer(self):
        """Starts the countdown timer for the current pose."""
        if not self.current_pose:
            messagebox.showinfo("Error", "Please select a pose first.")
            return

        if self.timer_running:
            self.pause_timer()
        else:
            # Reset time if it was finished or just starting
            if self.time_left <= 0 or self.time_left == YOGA_POSES[self.current_pose]["duration"]:
                 self.time_left = YOGA_POSES[self.current_pose]["duration"]
                 
            self.timer_running = True
            self.start_button.config(text="Pause Timer")
            self.countdown()

    def pause_timer(self):
        """Pauses the countdown timer."""
        if self.timer_id:
            self.master.after_cancel(self.timer_id)
            self.timer_running = False
            self.start_button.config(text="Resume Timer")

    def stop_timer(self):
        """Stops and resets the timer display."""
        if self.timer_id:
            self.master.after_cancel(self.timer_id)
            self.timer_id = None
        
        if self.current_pose:
            duration = YOGA_POSES[self.current_pose]["duration"]
            minutes = duration // 60
            seconds = duration % 60
            self.timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
            self.time_left = duration
            self.timer_running = False
            self.start_button.config(text="Start Pose Timer", state=tk.NORMAL)


    def countdown(self):
        """Decrements the timer and updates the display."""
        if self.time_left > 0 and self.timer_running:
            # Update display
            minutes = self.time_left // 60
            seconds = self.time_left % 60
            self.timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
            
            # Decrement time
            self.time_left -= 1
            
            # Schedule the next update after 1000ms (1 second)
            self.timer_id = self.master.after(1000, self.countdown)
            
        elif self.time_left == 0 and self.timer_running:
            # Timer finished
            self.timer_running = False
            self.timer_label.config(text="DONE!")
            self.start_button.config(text="Restart Pose", state=tk.NORMAL)
            messagebox.showinfo("Pose Complete", f"Congratulations! You held the {self.current_pose} for the full duration.")


if __name__ == '__main__':
    # Initialize Firebase-like global variables (required for Canvas environment)
    # They are not used in this Tkinter app, but kept for context awareness.
    if 'tk' in globals():
        root = tk.Tk()
        app = YogaApp(root)
        root.mainloop()
    else:
        print("Tkinter not found. Please run this script in an environment with Tkinter.")
# Code is designed to run locally using standard Python 3.5 
