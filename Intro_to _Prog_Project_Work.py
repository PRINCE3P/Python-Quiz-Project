import tkinter as tk
from tkinter import messagebox

# ------------------ QUIZ DATA ------------------
quiz_data = [
    {"question": "What is the capital of Ghana?", "options": ["Kumasi", "Accra", "Tamale", "Cape Coast"], "answer": "Accra"},
    {"question": "Which language is used for GUI in Python?", "options": ["HTML", "Tkinter", "C++", "Java"], "answer": "Tkinter"},
    {"question": "What is 5 + 3?", "options": ["6", "7", "8", "9"], "answer": "8"},
    {"question": "Which data structure uses key-value pairs?", "options": ["List", "Tuple", "Dictionary", "Set"], "answer": "Dictionary"}
]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Quiz Master")
        self.root.geometry("450x400")
        
        self.question_index = 0
        self.score = 0
        self.selected_option = tk.StringVar(value="none")

        # Container Frame
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True)

        self.show_home_screen()

    def clear_screen(self):
        """Removes all widgets from the main frame"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    # ------------------ SCREENS ------------------

    def show_home_screen(self):
        self.clear_screen()
        
        title = tk.Label(self.main_frame, text="Welcome to the Quiz!", font=("Arial", 20, "bold"))
        title.pack(pady=50)
        
        start_btn = tk.Button(
            self.main_frame, text="Start Quiz", font=("Arial", 14), 
            bg="#2ecc71", fg="white", padx=20, pady=10,
            command=self.load_question
        )
        start_btn.pack()

    def load_question(self):
        self.clear_screen()

        if self.question_index < len(quiz_data):
            q = quiz_data[self.question_index]
            
            # Question
            lbl = tk.Label(self.main_frame, text=f"Question {self.question_index + 1}", font=("Arial", 10, "italic"))
            lbl.pack(pady=(10, 0))
            
            question_lbl = tk.Label(self.main_frame, text=q["question"], font=("Arial", 14, "bold"), wraplength=400)
            question_lbl.pack(pady=20)

            # Options
            self.selected_option.set("none")
            for option in q["options"]:
                rb = tk.Radiobutton(self.main_frame, text=option, variable=self.selected_option, 
                                   value=option, font=("Arial", 12))
                rb.pack(anchor="w", padx=80, pady=5)

            # Submit Button
            submit_btn = tk.Button(self.main_frame, text="Next", font=("Arial", 12), 
                                  bg="#3498db", fg="white", width=10,
                                  command=self.next_action)
            submit_btn.pack(pady=30)
        else:
            self.show_result_screen()

    def show_result_screen(self):
        self.clear_screen()
        
        # Score display
        score_lbl = tk.Label(self.main_frame, text=f"Final Score: {self.score} / {len(quiz_data)}", 
                             font=("Arial", 22, "bold"), fg="#2c3e50")
        score_lbl.pack(pady=(60, 10))
        
        # Thank you message
        thanks_lbl = tk.Label(self.main_frame, text="Thank you for participating!", 
                              font=("Arial", 14, "italic"), fg="#7f8c8d")
        thanks_lbl.pack(pady=10)
        
        # Exit Button
        exit_btn = tk.Button(self.main_frame, text="Close App", command=self.root.quit, bg="#e74c3c", fg="white")
        exit_btn.pack(pady=30)

    # ------------------ LOGIC ------------------

    def next_action(self):
        selected = self.selected_option.get()
        if selected == "none":
            messagebox.showwarning("Warning", "Please select an option!")
            return
        
        if selected == quiz_data[self.question_index]["answer"]:
            self.score += 1
            
        self.question_index += 1
        self.load_question()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()