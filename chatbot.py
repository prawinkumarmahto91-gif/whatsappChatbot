import tkinter as tk
from tkinter import scrolledtext
import datetime

# ---- Responses ----
responses = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello! 😊",
    "how are you": "I am good 😊",
    "who are you": "I am your AI chatbot.",
    "what is your name": "I am a simple chatbot.",
    "who created you": "I was created by a developer.",
    "what are you doing": "I am chatting with you.",

    # Study / Productivity
    "how can i overcome distraction": "Focus on one task, remove distractions, and take short breaks.",
    "how to stay focused": "Work in short sessions and avoid multitasking.",
    "how to study": "Make a plan, stay consistent, and take breaks.",
    "i feel lazy": "Start small, even 5 minutes is enough.",
    "motivate me": "Start now. Progress is better than perfection.",

    # Tech / Programming
    "what is python": "Python is a programming language.",
    "what is ai": "AI means Artificial Intelligence.",
    "what is dsa": "DSA means Data Structures and Algorithms.",
    "which language is best": "Python is great for beginners.",

    # Fun / Casual
    "tell me a joke": "Why did the computer sleep? Because it was tired of processing! 😄",
    "do you like humans": "Yes, I like helping humans!",
    "are you real": "No, I am a virtual chatbot.",
    "can you think": "I can process data, not think like humans.",

    # Time / Date
    "what time is it": "I can't tell exact time, but you can check your system clock.",
    "what is today": "Today is a great day to learn something new!",

    # Help
    "help": "You can ask me simple questions about study, programming, or general topics.",
    "what can you do": "I can answer basic questions and chat with you.",

    # Ending
    "thank you": "You're welcome! 😊",
    "thanks": "Happy to help!",
    "bye": "Goodbye! 👋"
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return responses[key]
    return "Sorry, I don't understand yet."

# ---- Add message bubble ----
def add_message(message, sender="user"):
    if sender == "user":
        chat_area.insert(tk.END, f"You: {message}\n", "user")
    else:
        chat_area.insert(tk.END, f"Bot: {message}\n", "bot")
    chat_area.yview(tk.END)

# ---- Send message ----
def send_message(event=None):
    user_input = entry_box.get()
    if user_input.strip() == "":
        return

    add_message(user_input, "user")
    entry_box.delete(0, tk.END)

    if "bye" in user_input.lower():
        add_message("Goodbye! 👋", "bot")
        root.after(1000, root.destroy)
        return

    response = get_response(user_input)
    add_message(response, "bot")

# ---- GUI Setup ----
root = tk.Tk()
root.title("WhatsApp Chatbot")
root.geometry("400x550")
root.config(bg="#ECE5DD")  # WhatsApp background color

# ---- Header ----
header = tk.Label(root, text="🤖 AI Chatbot", bg="#075E54", fg="white",
                  font=("Arial", 14), pady=10)
header.pack(fill=tk.X)

# ---- Chat Area ----
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 10))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_area.config(state=tk.NORMAL, bg="#ECE5DD", bd=0)

# Tag styles (like chat bubbles)
chat_area.tag_config("user", foreground="white", background="#25D366",
                     justify="right", lmargin1=50, lmargin2=50, rmargin=5)

chat_area.tag_config("bot", foreground="black", background="#FFFFFF",
                     justify="left", lmargin1=5, lmargin2=5, rmargin=50)

# ---- Input Frame ----
frame = tk.Frame(root, bg="#ECE5DD")
frame.pack(fill=tk.X, padx=10, pady=5)

entry_box = tk.Entry(frame, font=("Arial", 12))
entry_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5), ipady=5)

entry_box.bind("<Return>", send_message)  # Press Enter to send

send_button = tk.Button(frame, text="Send", bg="#128C7E", fg="white",
                        command=send_message)
send_button.pack(side=tk.RIGHT)

# ---- Welcome Message ----
def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        msg = "Good morning ☀️"
    elif hour < 18:
        msg = "Good afternoon 🌤️"
    else:
        msg = "Good evening 🌙"
    add_message(msg + "\nWelcome to Chatbot!", "bot")

greet()

# ---- Run ----
root.mainloop()