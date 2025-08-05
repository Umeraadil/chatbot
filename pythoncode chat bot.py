import tkinter as tk
from tkinter import scrolledtext
from sentence_transformers import SentenceTransformer, util
import os

# ---------- Load Knowledge Base ----------
def load_knowledge(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return [line.strip() for line in lines if line.strip() and "?" in line]

knowledge_file = "C:/Users/itexam.ksu2/Desktop/data.txt"
knowledge_base = load_knowledge(knowledge_file)
questions = [line.split("?")[0] + "?" for line in knowledge_base]

# ---------- Load Embeddings ----------
model = SentenceTransformer('all-MiniLM-L6-v2')
question_embeddings = model.encode(questions)

# ---------- Response Logic ----------
def get_response(user_input):
    if not knowledge_base:
        return "Sorry, I don't have any information yet."

    user_embedding = model.encode(user_input)
    similarity = util.cos_sim(user_embedding, question_embeddings)[0]
    best_match_index = similarity.argmax().item()
    best_score = similarity[best_match_index].item()

    if best_score < 0.4:
        return "🤖 Sorry, I couldn't understand that. Try rephrasing it."

    return knowledge_base[best_match_index].split("?")[1].strip()

# ---------- GUI Chat Window ----------
def send_message():
    user_msg = user_input.get()
    if not user_msg.strip():
        return
    display_message(f"You 👤: {user_msg}", "user")
    response = get_response(user_msg)
    display_message(f"Bot 🤖: {response}", "bot")
    user_input.delete(0, tk.END)

def display_message(message, sender):
    if sender == "user":
        chat_area.insert(tk.END, "\n" + message + "\n", "user")
    else:
        chat_area.insert(tk.END, message + "\n", "bot")
    chat_area.yview(tk.END)

# ---------- Tkinter GUI ----------
window = tk.Tk()
window.title("StudyBuddy Chatbot 🤖")
window.geometry("600x700")
window.configure(bg="#f0f2f5")

# Header
header = tk.Label(window, text="💬 StudyBuddy: Your Learning Assistant", font=("Arial", 16, "bold"), bg="#0084ff", fg="white", pady=10)
header.pack(fill=tk.X)

# Chat Area
chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Segoe UI", 12), bg="white", fg="black", padx=10, pady=10)
chat_area.tag_config("user", foreground="#0b93f6", font=("Segoe UI", 12, "bold"))
chat_area.tag_config("bot", foreground="#333", font=("Segoe UI", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_area.insert(tk.END, "🤖 Bot: Hi! Ask me anything about computers or Word.\n", "bot")

# User Input
bottom_frame = tk.Frame(window, bg="#f0f2f5")
bottom_frame.pack(fill=tk.X, side=tk.BOTTOM)

user_input = tk.Entry(bottom_frame, font=("Segoe UI", 13), width=50)
user_input.pack(side=tk.LEFT, padx=(10,5), pady=10, expand=True, fill=tk.X)
user_input.insert(0, "Type your question here...")
user_input.bind("<FocusIn>", lambda e: user_input.delete(0, tk.END))
user_input.bind("<Return>", lambda event: send_message())

send_button = tk.Button(bottom_frame, text="Send ➤", font=("Segoe UI", 12), bg="#0084ff", fg="white", command=send_message)
send_button.pack(side=tk.RIGHT, padx=10, pady=10)

window.mainloop()
