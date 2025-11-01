# highlight_test.py
from flask_api.utils import highlight_matching_text, calculate_cosine_similarity

t1 = "Artificial Intelligence is transforming the way humans interact with technology."
t2 = "AI is changing how people use technology by enabling computers to learn from experience."

h1, h2 = highlight_matching_text(t1, t2)
sim = calculate_cosine_similarity(t1, t2)

print("Similarity:", sim)
print("Highlighted Text1:", h1[:300], "...")
print("Highlighted Text2:", h2[:300], "...")
