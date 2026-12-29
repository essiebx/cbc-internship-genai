# Embeddings in one idea: turn text into numbers, then close meaning = close numbers. TF-IDF is a simple, free embedding.
from sklearn.feature_extraction.text import TfidfVectorizer
#vectorizer turns text into TF-IDF matrix

from sklearn.metrics.pairwise import cosine_similarity
#this finds similarity between vectors

#our documents
s=[
    "The hostel in-time is 9:30 PM on weekdays.",
    "Students must return to the hostel by 9:30 at night on weekdays.",
    "The library is open from 8 AM to 10 PM.",
    "The bus pass costs Rs 18,000 per year.",
    #TASK: Add a sentence that means the same as sentence 1 with different words. What score does it get, and why?
    "Students need to be back in their rooms by 9:30 PM on weeknights.",
    
    
]

#build TF-IDF vectors
vec = TfidfVectorizer(stop_words="english").fit(s)
X = vec.transform(s)
print("Each sentence is now a vector of", X.shape[1], "numbers")
sim = cosine_similarity(X)
for i in range(1, 4): print(f"Sentence 1 vs {i + 1}: {sim[0, i]:.2f}")
q = vec.transform(["what time should I be back in the hostel"])
best = cosine_similarity(q, X)[0].argmax()
print("Closest to the question:", s[best])
print("Note: TF-IDF matches words. Neural embeddings (for example sentence-transformers) also match meaning with different words.")