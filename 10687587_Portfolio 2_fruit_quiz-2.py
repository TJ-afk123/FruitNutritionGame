# Name:  Thathsilu Jaysinghe
# Student Number: 10687587 

# This file is provided to you as a starting point for the "fruit_quiz.py" program of the Project
# of Programming Principles in Summer School, 2025.  It aims to give you just enough code to help ensure
# that your program is well structured.  Please use this file as the basis of your work.
# You are not required to reference it.

# The "pass" command tells Python to do nothing.  It is simply a placeholder to ensure that the starter file runs smoothly.
# They are not needed in your completed program.  Replace them with your own code as you complete the assignment.


# Import the necessary module(s).
import tkinter
from tkinter import messagebox  # Better to import specifically what we need
import random
import json



class ProgramGUI:

    def __init__(self):
        # Create the main window first so we can show error messages properly
        self.window = tkinter.Tk()
        self.window.title("Fruit Quiz")
        self.window.geometry("+0+0")

        try:
            with open('data.txt', 'r') as file:
                self.data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            messagebox.showerror("Error", "Missing/Invalid file")
            self.window.destroy()  # Clean up the window
            return
            
        # Check if we have enough fruit for the quiz
        if len(self.data) < 2:
            messagebox.showerror("Error", "Not enough fruit in data file")
            self.window.destroy()  # Clean up the window
            return
            
        # Initialize quiz tracking variables
        self.components = ["energy", "fibre", "sugar", "potassium"]
        self.questions_answered = 0
        self.correct_answers = 0
        
        # Create and add the question label
        self.question_label = tkinter.Label(
            self.window,
            text="Which fruit has more ",  # Initial text will be updated by show_question
            padx=10,
            pady=10,
            wraplength=300  # Added to handle long text
        )
        self.question_label.pack()
        
        # Create frame for buttons
        button_frame = tkinter.Frame(self.window)
        button_frame.pack(pady=10)
        
        # Create the choice buttons
        self.left_button = tkinter.Button(
            button_frame,
            width=20,
            command=lambda: self.check_answer('left')
        )
        self.left_button.pack(side=tkinter.LEFT, padx=5)
        
        self.right_button = tkinter.Button(
            button_frame,
            width=20,
            command=lambda: self.check_answer('right')
        )
        self.right_button.pack(side=tkinter.LEFT, padx=5)

        # Add a quit button
        quit_button = tkinter.Button(
            self.window,
            text="Quit",
            command=self.window.destroy
        )
        quit_button.pack(pady=10)
        
        # Show the first question
        self.show_question()
        
        # Start the main loop
        self.window.mainloop()
        
    def show_question(self):
        # Select two random fruits
        self.selected_fruits = random.sample(self.data, 2)
        
        # Select random component
        self.current_component = random.choice(self.components)
        
        # Update the question text
        component_names = {
            "energy": "energy (calories)",
            "fibre": "dietary fibre",
            "sugar": "sugar",
            "potassium": "potassium"
        }
        self.question_label.configure(
            text=f"Which fruit has more {component_names[self.current_component]}?"
        )
        
        # Update the button text
        self.left_button.configure(text=self.selected_fruits[0]['name'])
        self.right_button.configure(text=self.selected_fruits[1]['name'])

    def check_answer(self, choice):   
        # Get the values to compare
        left_value = float(self.selected_fruits[0][self.current_component])  # Convert to float for safe comparison
        right_value = float(self.selected_fruits[1][self.current_component])
        
        # Determine if answer was correct
        correct = False
        if choice == 'left' and left_value > right_value:  # Changed >= to > for strict comparison
            correct = True
        elif choice == 'right' and right_value > left_value:
            correct = True
        # Handle equal values - both answers should be correct
        elif left_value == right_value:
            correct = True
            
        # Update statistics
        self.questions_answered += 1
        if correct:
            self.correct_answers += 1
            
        # Show result message
        percentage = (self.correct_answers / self.questions_answered) * 100
        if correct:
            messagebox.showinfo(
                "Correct!",
                f"Score: {self.correct_answers}/{self.questions_answered} ({percentage:.1f}%)"
            )
        else:
            messagebox.showinfo(
                "Incorrect!",
                f"Score: {self.correct_answers}/{self.questions_answered} ({percentage:.1f}%)"
            )
            
        # Show next question
        self.show_question()

# Create an object of the ProgramGUI class to begin the program.
if __name__ == '__main__':  # Added main guard
    gui = ProgramGUI()


# If you have been paid to write this program, please delete this comment.
