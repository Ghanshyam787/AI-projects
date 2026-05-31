# ==========================================
#            AI STUDY ASSISTANT
# ==========================================

import random
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from collections import Counter
import pyttsx3
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkinter import ttk

nltk.download('punkt')

# ==========================================
#               VOICE ENGINE
# ==========================================
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ==========================================
#               SUMMARIZER
# ==========================================
def summarize_text(text):
    sentences = sent_tokenize(text)
    words = word_tokenize(text.lower())

    words = [w for w in words if w.isalpha() and len(w) > 3]
    freq = Counter(words)

    sentence_score = {}
    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in freq:
                sentence_score[sent] = sentence_score.get(sent, 0) + freq[word]

    summary = sorted(sentence_score, key=sentence_score.get, reverse=True)[:2]
    return " ".join(summary)

# ==========================================
#               QUIZ GENERATOR
# ==========================================
def generate_quiz(text):
    sentences = sent_tokenize(text)
    quiz = []

    for sent in sentences[:5]:
        words = word_tokenize(sent)
        keywords = [w for w in words if w.isalpha() and len(w) > 4]

        if not keywords:
            continue

        answer = random.choice(keywords)
        question = sent.replace(answer, "_____")

        quiz.append({"question": question, "answer": answer})

    if len(quiz) == 0 and len(sentences) > 0:
        sent = sentences[0]
        words = word_tokenize(sent)
        if words:
            answer = words[0]
            question = sent.replace(answer, "_____")
            quiz.append({"question": question, "answer": answer})

    return quiz

# ==========================================
#               TOPIC DETECTION
# ==========================================
def detect_topic(text):
    text = text.lower()

    math_words = ["equation", "algebra", "geometry", "number"]
    science_words = ["force", "energy", "cell", "atom"]
    cs_words = ["python", "program", "algorithm", "data", "computer"]

    score = {"Math":0, "Science":0, "Computer":0}

    for word in math_words:
        if word in text:
            score["Math"] += 1

    for word in science_words:
        if word in text:
            score["Science"] += 1

    for word in cs_words:
        if word in text:
            score["Computer"] += 1

    if max(score.values()) == 0:
        return "Unknown"

    return max(score, key=score.get)

# ==========================================
#           PERFORMANCE ANALYSIS
# ==========================================
def analyze(score, total, lang="english"):
    accuracy = score / total if total > 0 else 0

    if lang == "hindi":
        if accuracy > 0.8:
            return "बहुत बढ़िया प्रदर्शन!"
        elif accuracy > 0.5:
            return "अच्छा है, थोड़ा और अभ्यास करें।"
        else:
            return "और मेहनत की ज़रूरत है।"

    elif lang == "korean":
        if accuracy > 0.8:
            return "훌륭한 성과입니다!"
        elif accuracy > 0.5:
            return "좋습니다. 조금 더 연습하세요."
        else:
            return "더 많은 노력이 필요합니다."

    elif lang == "japanese":
        if accuracy > 0.8:
            return "素晴らしいです！"
        elif accuracy > 0.5:
            return "いいですが、もっと練習してください。"
        else:
            return "さらに努力が必要です。"

    else:
        if accuracy > 0.8:
            return "Excellent performance!"
        elif accuracy > 0.5:
            return "Good, but revise more."
        else:
            return "Need improvement."

# ==========================================
#               FILE INPUT
# ==========================================
def read_file_cli():
    print("\nFile Input Mode")
    path = input("Enter full file path (example: notes.txt): ").strip()

    if not path.endswith(".txt"):
        print("Only .txt files are supported.")
        return None

    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read().strip()

            if len(content) == 0:
                print("File is empty.")
                return None

            print("File loaded successfully!")
            return content

    except FileNotFoundError:
        print("File not found. Check path.")
    except Exception as e:
        print("Error reading file:", e)

    return None   

# ==========================================
#               CLI MODE
# ==========================================
def run_cli():
    print("\n=== CLI MODE ===")

    lang = input("Choose language (english/hindi/korean/japanese): ").lower()
    choice = input("1. Type notes\n2. Use file\nChoose: ")

    if choice == "2":
        text = read_file_cli()
        if not text:
            return
    else:
        text = input("Enter notes:\n")

    summary = summarize_text(text)
    print("\nSummary:", summary)
    speak(summary)

    topic = detect_topic(text)
    print("Topic:", topic)

    quiz = generate_quiz(text)
    score = 0

    for i, q in enumerate(quiz, 1):
        print(f"\nQ{i}: {q['question']}")
        ans = input("Answer: ")

        if ans.lower() == q["answer"].lower():
            score += 1

    print(f"\nScore: {score}/{len(quiz)}")
    print(analyze(score, len(quiz), lang))

# ==========================================
#           GUI FUNCTIONS
# ==========================================
def load_file_gui():
    path = file_entry.get().strip()

    if path:
        try:
            with open(path, "r", encoding="utf-8") as f:
                text_box.delete("1.0", tk.END)
                text_box.insert(tk.END, f.read())
                messagebox.showinfo("Success", "File loaded using path!")
                return
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "r", encoding="utf-8") as f:
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, f.read())

def generate_summary_gui():
    text = text_box.get("1.0", tk.END)

    if not text.strip():
        messagebox.showwarning("Warning", "Enter notes first")
        return

    summary = summarize_text(text)
    progress["value"] = 100
    root.update_idletasks()
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, summary)
    speak(summary)

def detect_topic_gui():
    text = text_box.get("1.0", tk.END)
    topic = detect_topic(text)
    messagebox.showinfo("Topic", topic)

def start_quiz_gui():
    text = text_box.get("1.0", tk.END)
    quiz = generate_quiz(text)

    if not quiz:
        messagebox.showinfo("Quiz", "Not enough content")
        return

    score = 0
    for q in quiz:
        ans = simple_input(q["question"])
        if ans and ans.lower() == q["answer"].lower():
            score += 1

    selected_lang = language_var.get()
    result = analyze(score, len(quiz), selected_lang)
    messagebox.showinfo("Result", f"{score}/{len(quiz)}\n{result}")

def simple_input(question):
    popup = tk.Toplevel(root)
    tk.Label(popup, text=question).pack()

    entry = tk.Entry(popup)
    entry.pack()

    result = []

    def submit():
        result.append(entry.get())
        popup.destroy()

    tk.Button(popup, text="Submit", command=submit).pack()
    root.wait_window(popup)

    return result[0] if result else None
# ========================================
#               SAVE NOTES
# ========================================
def save_result():
    result = result_box.get("1.0", tk.END)

    if not result.strip():
        messagebox.showwarning("Warning", "No result to save")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(result)

        messagebox.showinfo("Saved", "Result saved successfully!")
# ==========================================
#                  GUI MODE
# ==========================================
def run_gui():
    global root, text_box, result_box, file_entry, progress, language_var

    root = tk.Tk()
    language_var = tk.StringVar()
    language_var.set("english")
    root.title("AI Study Assistant")
    root.geometry("800x650")
    language_var = tk.StringVar()
    language_var.set("english")
    root.configure(bg="#1e1e2f")  # Dark background

    # ---------------- TITLE ----------------

    title = tk.Label(root, text="AI Study Assistant",
                     font=("Arial", 20, "bold"),
                     bg="#1e1e2f", fg="#00ffcc")
    title.pack(pady=10)

# ========================================        
        # Language Selection
# ========================================
    language_var = tk.StringVar()
    language_var.set("english")

    lang_frame = tk.Frame(root, bg="#1e1e2f")
    lang_frame.pack(pady=5)

    tk.Label(
        lang_frame,
        text="Select Language:",
        bg="#1e1e2f",
        fg="white",
        font=("Arial", 11)
    ).pack(side=tk.LEFT, padx=5)

    language_menu = tk.OptionMenu(
        lang_frame,
        language_var,
        "english",
        "hindi",
        "korean",
        "japanese"
    )

    language_menu.config(
        bg="#00ffcc",
        fg="black",
        font=("Arial", 10)
    )

    language_menu.pack(side=tk.LEFT)

    # ---------------- INPUT FRAME ----------------
    input_frame = tk.Frame(root, bg="#2b2b3c", bd=2, relief="ridge")
    input_frame.pack(pady=10, padx=20, fill="both")

    tk.Label(input_frame, text="Enter Notes:",
             font=("Arial", 12),
             bg="#2b2b3c", fg="white").pack(anchor="w", padx=10, pady=5)

    text_box = tk.Text(input_frame, height=8, width=80,
                       bg="#1e1e2f", fg="white",
                       insertbackground="white")
    text_box.pack(padx=10, pady=5)

    tk.Label(input_frame, text="Or Enter File Path:",
             bg="#2b2b3c", fg="white").pack(anchor="w", padx=10)

    file_entry = tk.Entry(input_frame, width=70,
                          bg="#1e1e2f", fg="white",
                          insertbackground="white")
    file_entry.pack(padx=10, pady=5)

    # ---------------- BUTTON FRAME ----------------
    button_frame = tk.Frame(root, bg="#1e1e2f")
    button_frame.pack(pady=10)

    def styled_button(text, command):
        return tk.Button(button_frame,
                         text=text,
                         command=command,
                         font=("Arial", 11, "bold"),
                         bg="#00ffcc",
                         fg="black",
                         activebackground="#00cc99",
                         width=18,
                         bd=0,
                         pady=5)

    styled_button("Load File", load_file_gui).grid(row=0, column=0, padx=10, pady=5)
    styled_button("Generate Summary", generate_summary_gui).grid(row=0, column=1, padx=10, pady=5)
    styled_button("Detect Topic", detect_topic_gui).grid(row=1, column=0, padx=10, pady=5)
    styled_button("Start Quiz", start_quiz_gui).grid(row=1, column=1, padx=10, pady=5)
    styled_button("Save Result", save_result).grid(row=2, column=0, padx=10, pady=5)

    # ---------------- PROGRESS BAR ----------------
    progress = ttk.Progressbar(
        root,
        orient="horizontal",
        length=400,
        mode="determinate"
    )

    progress.pack(pady=10)

    # ---------------- OUTPUT FRAME ----------------
    output_frame = tk.Frame(root, bg="#b7572e", bd=2, relief="ridge")
    output_frame.pack(pady=10, padx=20, fill="both")

    tk.Label(output_frame, text="Result:",
             font=("Arial", 12),
             bg="#2b2b3c", fg="white").pack(anchor="w", padx=10, pady=5)

    result_box = tk.Text(output_frame, height=8, width=80,
                         bg="#e8e8ec", fg="#E11717",
                         insertbackground="white")
    result_box.pack(padx=10, pady=5)

    root.mainloop()

# ==========================================
#               ENTRY POINT
# ==========================================
if __name__ == "__main__":
    mode = input("Select Mode:\n1. CLI\n2. GUI\nChoose: ")

    if mode == "1":
        run_cli()
    else:
        run_gui()