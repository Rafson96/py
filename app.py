
import gradio as gr
from sentence_transformers import SentenceTransformer, util
from langdetect import detect
from deep_translator import GoogleTranslator
from sklearn.feature_extraction.text import CountVectorizer
import numpy as np

# Load the sentence transformer model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Function to translate non-English text
def translate_to_english(text):
    try:
        lang = detect(text)
        if lang != 'en':
            return GoogleTranslator(source='auto', target='en').translate(text)
        return text
    except:
        return text

# Semantic similarity function
def semantic_similarity(t1, t2):
    t1, t2 = translate_to_english(t1), translate_to_english(t2)
    embeddings = model.encode([t1, t2], convert_to_tensor=True)
    return util.cos_sim(embeddings[0], embeddings[1]).item() * 100

# N-gram overlap
def ngram_overlap(t1, t2, n=2):
    v = CountVectorizer(ngram_range=(n, n)).fit([t1, t2])
    arr = v.transform([t1, t2]).toarray()
    intersect = np.minimum(arr[0], arr[1]).sum()
    union = np.maximum(arr[0], arr[1]).sum()
    return 100 * intersect / union if union else 0

# Keyword overlap
def keyword_overlap(t1, t2):
    set1, set2 = set(t1.lower().split()), set(t2.lower().split())
    return 100 * len(set1 & set2) / len(set1 | set2) if set1 | set2 else 0

# Final function to run plagiarism detection
def detect_plagiarism(text1, text2):
    sim = semantic_similarity(text1, text2)
    ngram = ngram_overlap(text1, text2)
    keyword = keyword_overlap(text1, text2)
    verdict = "✅ Plagiarized" if sim > 75 else "❌ Not Plagiarized"
    return f"{verdict}\n\nSemantic Similarity: {sim:.2f}%\nBigram Overlap: {ngram:.2f}%\nKeyword Overlap: {keyword:.2f}%"

# Launch Gradio app
gr.Interface(fn=detect_plagiarism,
             inputs=[gr.Textbox(lines=4, label="Text 1"),
                     gr.Textbox(lines=4, label="Text 2")],
             outputs="text",
             title="AI Plagiarism Detector",
             description="Detects plagiarism using semantic similarity, translation, and keyword matching.",
             allow_flagging="never").launch()
