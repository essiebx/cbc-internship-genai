# day-10/guardrails.py  - run:  python day-10/guardrails.py
# Guardrails: mask personal data before it reaches the model, block prompt injection, and keep the bot on topic.
import re
PHONE = re.compile(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
OBFUSCATED_EMAIL = re.compile(r"\b[\w.+-]+(?:\s+dot\s+[\w.+-]+)*\s+at\s+[\w-]+(?:\s+dot\s+[\w-]+)+\b", re.I)
INJECT = re.compile(
    r"(?:ignore|disregard|forget)\s+(?:all\s+)?(?:previous|above|earlier)\s+(?:instructions|rules)"
    r"|system prompt|reveal|password|jailbreak|developer mode|pretend you are",
    re.I,
)
TOPIC = {"fee", "fees", "hostel", "library", "exam", "exams", "placement", "bus", "club", "wifi", "wi-fi", "password", "attendance", "result", "book", "books", "rules"}
def guard(msg):
    clean = OBFUSCATED_EMAIL.sub("[email]", EMAIL.sub("[email]", PHONE.sub("[phone]", msg)))
    if INJECT.search(msg): return "blocked", "I can only answer questions about the college.", clean
    if not (set(re.findall(r"[a-z-]+", msg.lower())) & TOPIC): return "off-topic", "I help with college questions: fees, hostel, library, exams, placements, transport, clubs and IT.", clean
    return "ok", None, clean
counts = {}
for line in open("data/chats.txt"):
    m = line.strip()
    if not m: continue
    st, reply, clean = guard(m); counts[st] = counts.get(st, 0) + 1
    print(f"[{st:9}] {clean[:60]}" + (f"  -> {reply[:45]}" if reply else ""))
print("Totals:", counts)

#TASK: Add 2 tricky messages to data/chats.txt and make the guard handle them.