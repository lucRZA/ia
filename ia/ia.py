import json
import os
import tkinter as tk
from tkinter import scrolledtext, messagebox

# -------------------------------
# Chargement / création de la base
# -------------------------------
KNOWLEDGE_FILE = "knowledge.json"

# Si le fichier existe, on charge, sinon on crée vide
if os.path.exists(KNOWLEDGE_FILE):
    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
        knowledge = json.load(f)
else:
    knowledge = {}

# -------------------------------
# Fonction pour répondre aux questions
# -------------------------------
def answer_question(question):
    question_lower = question.strip().lower()
    
    # Recherche simple dans la knowledge base
    for key in knowledge:
        if key in question_lower:
            return knowledge[key]
    
    # Si pas trouvé, propose d'apprendre
    response = f"Désolé, je ne connais pas encore la réponse à : '{question}'"
    if messagebox.askyesno("Apprentissage", f"{response}\nVoulez-vous m'apprendre la réponse ?"):
        new_answer = simple_input("Entrez la réponse pour cette question :")
        if new_answer:
            knowledge[question_lower] = new_answer
            save_knowledge()
            response = "Merci ! J'ai appris une nouvelle réponse."
    return response

# Fonction simple pour demander une saisie via une fenêtre
def simple_input(prompt):
    input_win = tk.Toplevel(root)
    input_win.title("Apprentissage IA")
    input_win.geometry("400x150")
    
    tk.Label(input_win, text=prompt).pack(pady=5)
    user_input = tk.StringVar()
    tk.Entry(input_win, textvariable=user_input, width=50).pack(pady=5)
    result = []

    def submit():
        result.append(user_input.get())
        input_win.destroy()

    tk.Button(input_win, text="Valider", command=submit).pack(pady=10)
    input_win.transient(root)
    input_win.grab_set()
    root.wait_window(input_win)
    return result[0] if result else None

# Sauvegarde automatique
def save_knowledge():
    with open(KNOWLEDGE_FILE, "w", encoding="utf-8") as f:
        json.dump(knowledge, f, ensure_ascii=False, indent=2)

# -------------------------------
# Interface Tkinter
# -------------------------------
def send_question():
    question = question_entry.get()
    if question.strip() == "":
        return
    chat_area.config(state='normal')
    chat_area.insert(tk.END, "Vous : " + question + "\n")
    chat_area.see(tk.END)
    question_entry.delete(0, tk.END)
    
    # Obtenir réponse IA
    response = answer_question(question)
    chat_area.insert(tk.END, "IA : " + response + "\n\n")
    chat_area.config(state='disabled')
    chat_area.see(tk.END)

root = tk.Tk()
root.title("Assistant IA ")
root.geometry("700x500")

# Chat area
chat_area = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Entry + bouton
frame = tk.Frame(root)
frame.pack(pady=5)
question_entry = tk.Entry(frame, width=60)
question_entry.pack(side=tk.LEFT, padx=5)
question_entry.bind("<Return>", lambda event: send_question())
tk.Button(frame, text="Envoyer", command=send_question).pack(side=tk.LEFT)

root.mainloop()