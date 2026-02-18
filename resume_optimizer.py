import re
from collections import Counter
import nltk

# Make sure you have NLTK stopwords downloaded once:
# >>> import nltk
# >>> nltk.download('stopwords')

from nltk.corpus import stopwords

# Load resume and job description
with open("resume.txt", "r", encoding="utf-8") as f:
 resume_text = f.read().lower()

with open("job_description.txt", "r", encoding="utf-8") as f:
 job_text = f.read().lower()

# Simple preprocessing: remove punctuation
resume_text = re.sub(r'[^a-z\s]', '', resume_text)
job_text = re.sub(r'[^a-z\s]', '', job_text)

# Stopword removal
stop_words = set(stopwords.words("english"))
resume_words = [w for w in resume_text.split() if w not in stop_words]
job_words = [w for w in job_text.split() if w not in stop_words]

# Count word frequencies
resume_counts = Counter(resume_words)
job_counts = Counter(job_words)

# Synonym handling (expand resume text with equivalents)
synonyms = {
 "ml": "machine learning",
 "ai": "artificial intelligence",
 "sql": "structured query language",
 "db": "database"
}
for short, full in synonyms.items():
 if short in resume_text:
 resume_text += " " + full

# Phrase detection (skills as multi-word terms)
skills_phrases = ["machine learning", "data analysis", "project management",
 "cloud computing", "data visualization"]

missing_phrases = [phrase for phrase in skills_phrases if phrase in job_text and phrase not in resume_text]

# Find missing keywords
missing_keywords = [word for word in job_counts if word not in resume_counts]

# Action verb suggestions
weak_phrases = ["responsible for", "worked on", "helped with", "assisted"]
strong_verbs = ["led", "developed", "optimized", "implemented", "designed"]

weak_found = [phrase for phrase in weak_phrases if phrase in resume_text]

# Scoring
matched = sum(1 for word in job_counts if word in resume_counts)
score = (matched / len(job_counts)) * 100

# === Report ===
print("=== Resume Optimizer Report ===")
print("Resume length (words):", len(resume_words))
print("Job description length (words):", len(job_words))
print("\nMissing single-word keywords:", missing_keywords)
print("\nMissing skill phrases:", missing_phrases)
print("\nWeak phrases found:", weak_found)
if weak_found:
 print("⚠ Consider replacing them with stronger verbs like:", strong_verbs)
print("\nResume Match Score:", round(score, 2), "%")
