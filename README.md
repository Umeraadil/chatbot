# 💬 StudyBuddy Chatbot (Python + Tkinter)

**StudyBuddy** is a simple desktop-based chatbot built with Python and Tkinter that responds to user questions based on a custom knowledge base stored in a `.txt` file. It uses `sentence-transformers` (MiniLM) to compute semantic similarity between user queries and stored questions, providing the most relevant answer.

---

## 🧠 How It Works

1. **Knowledge Base**: The bot loads a `.txt` file containing question-answer pairs (formatted as `Question?Answer`).
2. **Embeddings**: It uses `SentenceTransformer` to embed questions semantically.
3. **Similarity Matching**: When a user asks something, it calculates cosine similarity between the input and stored questions.
4. **GUI**: A user-friendly chat interface built with Tkinter.

---

## 📸 Screenshot

> _(Add a screenshot of the app here if you want)_

---

## 🗂️ File Structure

```bash
chatbot/
├── chatbot.py               # Main GUI chatbot script
├── data.txt                 # Knowledge base (Question?Answer)
├── README.md                # Project description
├── requirements.txt         # Dependencies
```

---

## 📋 Knowledge Base Format

The `data.txt` file should contain one QA pair per line, like this:

```
What is a computer?A computer is an electronic device that processes data.
What is a word processor?A word processor is software used for creating and editing documents.
```

Each line must include a `?` to split the question from the answer.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/studybuddy-chatbot.git
cd studybuddy-chatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually install:

```bash
pip install sentence-transformers tkinter
```

### 3. Run the Chatbot

```bash
python chatbot.py
```

---

## ⚙️ Dependencies

- `sentence-transformers`
- `tkinter` (built-in for most Python installs)
- `scikit-learn` (indirectly required by transformers)

---

## 🛠️ Features

- Offline chatbot using local `.txt` knowledge
- Embedding-based semantic search (MiniLM)
- Interactive GUI with styled chat
- Responsive message scroll & input field

---

## 🔄 To-Do / Ideas

- Add ability to reload knowledge base during runtime
- Allow editing/updating of Q&A pairs via GUI
- Add voice-to-text and text-to-speech support
- Export chat history

---

## 📜 License

This project is licensed under the MIT License.  
Feel free to use, modify, and distribute it for learning or real-world apps.

---

## 👤 Author

**Umer Aadil**  
📧 umeraadil77@gmail.com

---

## 🙌 Contributions

Have ideas or improvements?  
Open an issue or submit a pull request — all contributions are welcome.
