# utils.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import difflib

def calculate_cosine_similarity(text1: str, text2: str) -> float:
    """Return cosine similarity (0..1) between two texts."""
    if not text1: text1 = ""
    if not text2: text2 = ""
    vectorizer = TfidfVectorizer().fit_transform([text1, text2])
    sim = cosine_similarity(vectorizer[0:1], vectorizer[1:2])[0][0]
    return float(sim)

def highlight_matching_text(text1: str, text2: str):
    """
    Return two HTML strings where matching blocks are wrapped with <mark> tags.
    Uses difflib.SequenceMatcher to find matching blocks.
    """
    matcher = difflib.SequenceMatcher(None, text1, text2)
    blocks = matcher.get_matching_blocks()

    def wrap(text, blocks, for_text1=True):
        out = []
        last = 0
        for b in blocks:
            start = b.a if for_text1 else b.b
            size = b.size
            if size == 0:
                continue
            # append non-matching
            out.append(text[last:start])
            # append highlighted matching
            out.append(f"<mark>{text[start:start+size]}</mark>")
            last = start + size
        out.append(text[last:])
        return "".join(out)

    return wrap(text1, blocks, True), wrap(text2, blocks, False)
