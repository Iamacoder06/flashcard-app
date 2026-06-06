import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Flashcard Quiz App")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0f0f0")
        
        self.flashcards = []
        self.current_index = 0
        self.is_answer_shown = False
        self.data_file = "flashcards.json"
        
        self.load_flashcards()
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_label = tk.Label(self.root, text="Flashcard Quiz App", font=("Arial", 20, "bold"), bg="#f0f0f0")
        title_label.pack(pady=10)
        
        # Card counter
        self.counter_label = tk.Label(self.root, text="", font=("Arial", 10), bg="#f0f0f0", fg="#666")
        self.counter_label.pack(pady=5)
        
        # Flashcard display
        self.card_frame = tk.Frame(self.root, bg="white", relief="solid", bd=2)
        self.card_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.card_label = tk.Label(self.card_frame, text="No flashcards yet", font=("Arial", 16), 
                                    bg="white", wraplength=500, justify="center")
        self.card_label.pack(expand=True, fill="both", padx=20, pady=40)
        
        # Show Answer button
        self.show_answer_btn = tk.Button(self.root, text="Show Answer", command=self.toggle_answer, 
                                         font=("Arial", 12), bg="#4CAF50", fg="white", padx=20, pady=10)
        self.show_answer_btn.pack(pady=10)
        
        # Navigation buttons frame
        nav_frame = tk.Frame(self.root, bg="#f0f0f0")
        nav_frame.pack(pady=10)
        
        prev_btn = tk.Button(nav_frame, text="Previous", command=self.previous_card, 
                            font=("Arial", 11), bg="#2196F3", fg="white", padx=15, pady=8)
        prev_btn.pack(side="left", padx=5)
        
        next_btn = tk.Button(nav_frame, text="Next", command=self.next_card, 
                            font=("Arial", 11), bg="#2196F3", fg="white", padx=15, pady=8)
        next_btn.pack(side="left", padx=5)
        
        # Action buttons frame
        action_frame = tk.Frame(self.root, bg="#f0f0f0")
        action_frame.pack(pady=10)
        
        add_btn = tk.Button(action_frame, text="Add Card", command=self.add_card, 
                           font=("Arial", 11), bg="#FF9800", fg="white", padx=15, pady=8)
        add_btn.pack(side="left", padx=5)
        
        edit_btn = tk.Button(action_frame, text="Edit Card", command=self.edit_card, 
                            font=("Arial", 11), bg="#FF9800", fg="white", padx=15, pady=8)
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = tk.Button(action_frame, text="Delete Card", command=self.delete_card, 
                              font=("Arial", 11), bg="#f44336", fg="white", padx=15, pady=8)
        delete_btn.pack(side="left", padx=5)
        
        self.update_display()
    
    def update_display(self):
        if not self.flashcards:
            self.card_label.config(text="No flashcards yet\n\nClick 'Add Card' to create one!")
            self.counter_label.config(text="")
            self.show_answer_btn.config(state="disabled")
            return
        
        self.show_answer_btn.config(state="normal")
        self.counter_label.config(text=f"Card {self.current_index + 1} of {len(self.flashcards)}")
        
        if self.is_answer_shown:
            self.card_label.config(text=self.flashcards[self.current_index]["answer"], 
                                  font=("Arial", 14))
            self.show_answer_btn.config(text="Hide Answer")
        else:
            self.card_label.config(text=self.flashcards[self.current_index]["question"], 
                                  font=("Arial", 16, "bold"))
            self.show_answer_btn.config(text="Show Answer")
    
    def toggle_answer(self):
        if self.flashcards:
            self.is_answer_shown = not self.is_answer_shown
            self.update_display()
    
    def next_card(self):
        if self.flashcards:
            self.current_index = (self.current_index + 1) % len(self.flashcards)
            self.is_answer_shown = False
            self.update_display()
    
    def previous_card(self):
        if self.flashcards:
            self.current_index = (self.current_index - 1) % len(self.flashcards)
            self.is_answer_shown = False
            self.update_display()
    
    def add_card(self):
        question = simpledialog.askstring("Add Flashcard", "Enter question:")
        if question is None:
            return
        
        answer = simpledialog.askstring("Add Flashcard", "Enter answer:")
        if answer is None:
            return
        
        self.flashcards.append({"question": question, "answer": answer})
        self.save_flashcards()
        self.current_index = len(self.flashcards) - 1
        self.is_answer_shown = False
        self.update_display()
        messagebox.showinfo("Success", "Flashcard added successfully!")
    
    def edit_card(self):
        if not self.flashcards:
            messagebox.showwarning("Edit", "No flashcards to edit!")
            return
        
        question = simpledialog.askstring("Edit Flashcard", "Enter new question:", 
                                         initialvalue=self.flashcards[self.current_index]["question"])
        if question is None:
            return
        
        answer = simpledialog.askstring("Edit Flashcard", "Enter new answer:", 
                                       initialvalue=self.flashcards[self.current_index]["answer"])
        if answer is None:
            return
        
        self.flashcards[self.current_index]["question"] = question
        self.flashcards[self.current_index]["answer"] = answer
        self.save_flashcards()
        self.is_answer_shown = False
        self.update_display()
        messagebox.showinfo("Success", "Flashcard updated successfully!")
    
    def delete_card(self):
        if not self.flashcards:
            messagebox.showwarning("Delete", "No flashcards to delete!")
            return
        
        if messagebox.askyesno("Delete", f"Delete this flashcard?\n\nQ: {self.flashcards[self.current_index]['question']}"):
            self.flashcards.pop(self.current_index)
            self.save_flashcards()
            
            if self.flashcards:
                self.current_index = min(self.current_index, len(self.flashcards) - 1)
            else:
                self.current_index = 0
            
            self.is_answer_shown = False
            self.update_display()
            messagebox.showinfo("Success", "Flashcard deleted!")
    
    def save_flashcards(self):
        with open(self.data_file, "w") as f:
            json.dump(self.flashcards, f, indent=2)
    
    def load_flashcards(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r") as f:
                    self.flashcards = json.load(f)
            except:
                self.flashcards = []
        else:
            self.flashcards = []

if __name__ == "__main__":
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()
