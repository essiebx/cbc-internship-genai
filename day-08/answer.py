"""
# day-08/answer.py  - run:  python day-08/answer.py
# Answer with a source, and know when to say "I do not know". Without an API key we pick the best sentence (extractive);
# with a key you send the Day 7 prompt to the model instead. The threshold is what stops made-up answers.
import json, re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
C = json.load(open("data/chunks.json"))
S = [(c["doc"], s.strip()) for c in C for s in re.split(r"(?<=[.!?])\s+", c["text"]) if len(s.strip()) > 15]
S = list(dict.fromkeys(S))                      # chunks overlap: drop repeated sentences
vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)); X = vec.fit_transform([s for _, s in S])
MIN = 0.20
def answer(q):
    sc = cosine_similarity(vec.transform([q]), X)[0]; i = int(sc.argmax())
    if sc[i] < MIN: return "I do not know, please ask the office.", None, float(sc[i])
    return S[i][1], S[i][0], float(sc[i])
for q in ["What is the late fee for tuition?", "How many books can I borrow?", "Is there a swimming pool?", "When does the bus leave?"]:
    a, src, s = answer(q)
    print(f"Q: {q}\nA: {a}" + (f"  [source: {src}]" if src else "") + f"  (score {s:.2f})")


"""

#TASK: Change MIN to 0.05 and run again: what goes wrong with the swimming pool question?

# day-08/answer.py  - run:  python day-08/answer.py
# Answer with a source, and know when to say "I do not know". Without an API key we pick the best sentence (extractive);
# with a key you send the Day 7 prompt to the model instead. The threshold is what stops made-up answers.
import json, re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
C = json.load(open("data/chunks.json"))
S = [(c["doc"], s.strip()) for c in C for s in re.split(r"(?<=[.!?])\s+", c["text"]) if len(s.strip()) > 15]
S = list(dict.fromkeys(S))                      # chunks overlap: drop repeated sentences
vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)); X = vec.fit_transform([s for _, s in S])
MIN = 0.05
def answer(q):
    sc = cosine_similarity(vec.transform([q]), X)[0]; i = int(sc.argmax())
    if sc[i] < MIN: return "I do not know, please ask the office.", None, float(sc[i])
    return S[i][1], S[i][0], float(sc[i])
for q in ["What is the late fee for tuition?", "How many books can I borrow?", "Is there a swimming pool?", "When does the bus leave?"]:
    a, src, s = answer(q)
    print(f"Q: {q}\nA: {a}" + (f"  [source: {src}]" if src else "") + f"  (score {s:.2f})")    