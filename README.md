
# 🧠 AI Plagiarism Detection System

This project is an advanced plagiarism detection tool that uses **semantic similarity**, **multilingual translation**, and **text overlap techniques** to determine whether two pieces of text are plagiarized.

## 🔍 What It Does
- Computes semantic similarity using BERT-based sentence embeddings
- Detects and translates non-English input automatically
- Calculates bigram/trigram (n-gram) overlap
- Computes keyword overlap score
- Displays a verdict: ✅ Plagiarized or ❌ Not Plagiarized

## 🖼️ Features
- ✅ Sentence Embeddings (MiniLM from Sentence Transformers)
- 🌐 Multilingual Support via Google Translate
- 🔁 N-gram and Keyword Overlap Scores
- 📊 Gradio-based web UI
- 📁 Upload dataset or manual text input

## 🚀 How to Run

### Option 1: Run locally
1. Clone this repo
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python app.py
```

### Option 2: Run online (Hugging Face Spaces)
1. Go to [https://huggingface.co/spaces](https://huggingface.co/spaces)
2. Create a new Space (Gradio + Python)
3. Upload `app.py`, `requirements.txt`, and optionally a sample CSV or images

## 📦 Files in This Project
- `app.py` – Gradio-based interface for plagiarism checking
- `requirements.txt` – List of dependencies
- `plagiarism_dataset.csv` – Sample dataset for testing
- `README.md` – This file

## 🧪 Example Input

**Text 1:** La inteligencia artificial está cambiando el mundo.  
**Text 2:** Artificial intelligence is changing the world.

**Output:**
```
✅ Plagiarized
Semantic Similarity: 91.22%
Bigram Overlap: 85.45%
Keyword Overlap: 77.90%
```

🚀 Try the live demo: [AI Plagiarism Detector on Hugging Face](https://huggingface.co/spaces/SrishtiB/AI_Plagiarism_Detector)


## 👩‍💻 Developed By
**Srishti Bhatnagar**  
Machine learning and AI Research Student | Data Analysis Student
📧 srishtibhatnagar051@gmail.com

---

Enjoy detecting plagiarism smarter and faster with AI! 🚀
