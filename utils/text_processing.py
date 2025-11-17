import re
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords", quiet=True)

def extract_keywords(text):
    stop_words = set(stopwords.words("english"))
    words = re.findall(r"[a-zA-Z]+", text.lower())
    keywords = [w for w in words if w not in stop_words and len(w) > 2]
    return keywords
