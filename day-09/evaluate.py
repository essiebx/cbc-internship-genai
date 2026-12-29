# day-09/evaluate.py  - run:  python day-09/evaluate.py
# You cannot improve what you do not measure. 12 questions with the right document: is it in the top 1? the top 3?
import csv, json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
C = json.load(open("data/chunks.json")); E = list(csv.DictReader(open("data/eval.csv")))
def run(ngram):
    vec = TfidfVectorizer(stop_words="english", ngram_range=ngram); X = vec.fit_transform([c["text"] for c in C])
    h1 = h3 = 0; miss = []
    for e in E:
        order = cosine_similarity(vec.transform([e["question"]]), X)[0].argsort()[::-1]
        docs = []
        for i in order:
            if C[i]["doc"] not in docs: docs.append(C[i]["doc"])
            if len(docs) == 3: break
        h1 += docs[0] == e["doc"]; h3 += e["doc"] in docs
        if docs[0] != e["doc"]: miss.append(e["question"])
    return h1, h3, miss
for ng in [(1, 1), (1, 2)]:
    h1, h3, miss = run(ng)
    print(f"ngram {ng}: hit@1 {h1}/{len(E)} = {h1 / len(E) * 100:.0f} %, hit@3 {h3}/{len(E)} = {h3 / len(E) * 100:.0f} %")
print("Missed at top 1:", miss or "none")

#TASK: Add 3 questions of your own to data/eval.csv and run again.