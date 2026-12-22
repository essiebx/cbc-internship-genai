
"""

# day-02/prompts.py  - run:  python day-02/prompts.py
# Prompt basics: a good prompt has a role, a task, context, a format and an example. Score prompts and fill a template.
This code creates a Python file called prompts.py that demonstrates basic prompt engineering. It teaches you how to evaluate prompts, compare their quality, and generate prompts dynamically using a reusable template.

import re
CHECKS = {"role": r"\byou are\b", "task": r"\b(answer|write|list|explain|summari[sz]e|classify)\b", "context": r"\b(context|use only|from the text|handbook)\b",
          "format": r"\b(bullet|json|table|one line|in \d+ words|steps)\b", "example": r"\b(example|e\.g\.|for instance)\b"}
def score(p): return [k for k, rx in CHECKS.items() if re.search(rx, p, re.I)]
prompts = {
    "weak": "tell me about hostel",
    "better": "You are a college help desk. Answer the student's question about the hostel in one line.",
    "best": "You are a college help desk. Use only the handbook text below as context. Answer in 2 bullet points. "
            "If the text does not say, reply 'I do not know'. Example: Q: Library hours? A: - 8 AM to 10 PM on weekdays",
}
for name, p in prompts.items():
    s = score(p); print(f"{name:6} {len(s)}/5 {s}  | about {round(len(p.split()) * 1.3)} tokens")
TEMPLATE = "You are a college help desk. Use only this context:\n{context}\nQuestion: {question}\nAnswer in one line."
filled = TEMPLATE.format(context="In-time is 9:30 PM on weekdays.", question="When must I be back on a Monday?")
print("--- filled template ---\n" + filled)

"""


# day-02/prompts.py
# Run: python day-02/prompts.py

"""
PROMPT ENGINEERING BASICS

A good prompt often includes:
1. Role
2. Task
3. Context
4. Output format
5. Example

This exercise demonstrates basic prompt evaluation,
comparison and reusable prompt templates.
"""

# ==================================================
# 1. IMPORTING LIBRARIES
# ==================================================

# re = Regular Expression library.
# It allows us to search, match and manipulate text
# using predefined patterns.
#
# Regular expressions, or regex, are sequences of
# characters that define a search pattern.
# They are used to match, locate and manipulate text.

"""
- re.search() searches for a pattern.
- r"" defines a raw string.
- \b identifies a word boundary.
- re.I makes the search case-insensitive.

This becomes important when evaluating prompts.
"""

import re


# ==================================================
# 2. DEFINING PROMPT EVALUATION CRITERIA
# ==================================================

# CHECKS is a Python dictionary.
# It contains five criteria and their corresponding
# regular expression patterns.

"""
Criterion       What it checks

Role            Does the prompt assign the AI a role?
Task            Does it tell the AI what to do?
Context         Does it provide or restrict the information to use?
Format          Does it specify how the answer should look?
Example         Does it provide an example of the expected response?
"""

CHECKS = {
    "role": r"\byou are\b",

    # The program checks for action verbs that describe
    # what the AI should do.
    "task": r"\b(answer|write|list|explain|summari[sz]e|classify)\b",

    # The program looks for phrases that indicate whether
    # context is provided or restricted.
    "context": r"\b(context|use only|from the text|handbook)\b",

    # The program checks for keywords that specify
    # the desired format of the answer.
    "format": r"\b(bullet|json|table|one line|in \d+ words|steps)\b",

    # The program looks for phrases that indicate
    # whether an example is provided.
    "example": r"\b(example|e\.g\.|for instance)\b"
}


# ==================================================
# 3. DEFINING THE SCORING FUNCTION
# ==================================================

# This function accepts a prompt as input.
# It checks which of the five predefined criteria
# appear in the prompt.

"""
This function iterates through the CHECKS dictionary
and uses re.search() to check if each pattern is
found in the prompt.

The re.I flag makes the search case-insensitive.

If a pattern is found, the corresponding key
is added to the resulting list.

Explanation:
- CHECKS.items() retrieves each criterion and its
  corresponding pattern.
- re.search() checks whether the pattern exists
  in the prompt.
- The if condition retains only the criteria
  that match.
- The resulting list contains the characteristics
  detected.
"""

def score(p):

    return [
        k for k, rx in CHECKS.items()
        if re.search(rx, p, re.I)
    ]


# ==================================================
# 4. TESTING THE SCORING FUNCTION
# ==================================================

# Example prompt

prompt = "You are a helpful assistant. Explain the topic in a table."

result = score(prompt)

print("--- Example prompt test ---")
print("Prompt:", prompt)
print("Score:", len(result), "/5")
print("Criteria:", result)

# Expected output:
# ['role', 'task', 'format']

"""
Why?

- Role: "You are" exists.
- Task: "Explain" exists.
- Context: No context-related keyword.
- Format: "Table" exists.
- Example: No example.

Therefore, the prompt scores 3/5.
"""


# ==================================================
# 5. WRITING MY OWN PROMPT: LIBRARY RULES
# ==================================================

# Today's task:
# Write your own prompt for library rules that scores 5/5.

library_prompt = (
    "You are a university librarian. "
    "Use only the official library handbook provided as context. "
    "Answer the student's question about library rules. "
    "Present your answer in 3 bullet points. "
    "If the handbook does not contain the answer, say 'Information not available'. "
    "Example: Q: Can I borrow books? "
    "A: - Yes, registered students can borrow books."
)

# Evaluate the library rules prompt.

result = score(library_prompt)

print("\n--- Library rules prompt test ---")
print("Score:", len(result), "/5")
print("Criteria:", result)

# Expected output:
# Score: 5 /5
# Criteria: ['role', 'task', 'context', 'format', 'example']

"""
Why does it score 5/5?

- Role: University librarian.
- Task: Answer the student's question.
- Context: Use only the official library handbook.
- Format: Present the answer in 3 bullet points.
- Example: Provides an example of a question and answer.

Important:
The scoring function only checks for keywords.
It does not establish whether the prompt is actually
clear, accurate or effective.
"""


# ==================================================
# 6. COMPARING DIFFERENT PROMPTS
# ==================================================

# We define different prompts with different levels
# of detail and instructions.

prompts = {

    "weak": "What time should I return to the hostel?",

    "better": (
        "You are a college help desk. "
        "Answer the student's question about the hostel in one line."
    ),

    "best": (
        "You are a college help desk. "
        "Use only the handbook text below as context. "
        "Answer in 2 bullet points. "
        "If the text does not say, reply 'I do not know'. "
        "Example: Q: Library hours? "
        "A: - 8 AM to 10 PM on weekdays"
    ),

    "advanced": (
        "You are a university accommodation assistant. "
        "Use only the provided handbook. "
        "Answer in JSON. "
        "If information is missing, return unknown. "
        "Example: {'return_time': '9:30 PM'}"
    ),

    # Adding today's library rules prompt to the comparison.
    "library_rules": library_prompt

}


"""
Why do the prompts receive different scores?

Weak:
- No role, context, format or example.
- It does contain a task-related keyword: return.

Better:
- Adds a role, task and output format.
- Does not explicitly provide context.

Best:
- Adds explicit context restrictions and an example.
- Specifies how to respond when information is missing.

Advanced:
- Specifies a role, context, JSON output format
  and an example.
- Adds an instruction for handling missing information.

Library rules:
- Contains all five prompt components.
"""


# ==================================================
# 7. EVALUATING AND PRINTING PROMPT SCORES
# ==================================================

"""
Iterating through all the prompts.

What happens here?

1. prompts.items() retrieves each prompt's name and content.
2. score(p) evaluates the prompt.
3. len(s) counts the criteria detected.
4. {name:8} reserves eight character spaces for the prompt name.
5. p.split() separates the prompt into words.
6. len(p.split()) counts the words.
7. Multiplying by 1.3 estimates the token count.

The token count is only a rough estimate.
Actual tokenization depends on the model and tokenizer.
"""

for name, p in prompts.items():

    s = score(p)

    print(
        f"{name:14} "
        f"{len(s)}/5 "
        f"{s} "
        f"| about {round(len(p.split()) * 1.3)} tokens"
    )


# ==================================================
# 8. UNDERSTANDING THE LIMITATIONS OF KEYWORD SCORING
# ==================================================

# Experiment:
# Can a bad prompt still receive a score of 5/5?

bad_prompt = (
    "You are a university librarian. "
    "Answer incorrectly. "
    "Use only the handbook context. "
    "Respond in JSON. "
    "Example: {'answer': 'wrong'}"
)

bad_result = score(bad_prompt)

print("\n--- Bad prompt experiment ---")
print("Score:", len(bad_result), "/5")
print("Criteria:", bad_result)

"""
Observation:

The bad prompt can still receive 5/5 because
it contains keywords associated with all five criteria.

However, it explicitly instructs the AI to answer incorrectly.

This demonstrates that keyword detection is not
the same as semantic prompt evaluation.

The scoring function checks the presence of words,
not the quality or meaning of instructions.
"""


# ==================================================
# 9. CREATING A REUSABLE PROMPT TEMPLATE
# ==================================================

"""
Instead of writing an entirely new prompt every time,
we create a reusable prompt structure.

It has two placeholders:

- {context}: The information the AI should use.
- {question}: The question the user wants answered.

We can reuse this structure for different questions
and different information.
"""

TEMPLATE = (
    "You are a college help desk. "
    "Use only this context:\n"
    "{context}\n"
    "Question: {question}\n"
    "Answer in one line."
)


# ==================================================
# 10. FILLING THE TEMPLATE DYNAMICALLY
# ==================================================

"""
What happens here?

1. TEMPLATE is the reusable structure.
2. .format() fills in the placeholders.

Context:
"In-time is 9:30 PM on weekdays."

Question:
"When must I be back on a Monday?"

Python's .format() method replaces the placeholders
with the actual values supplied.
"""

filled = TEMPLATE.format(

    context="In-time is 9:30 PM on weekdays.",

    question="When must I be back on a Monday?"

)


# ==================================================
# 11. DISPLAYING THE FINAL PROMPT
# ==================================================

print("\n--- Filled template ---")

print(filled)


# ==================================================
# END OF DAY 02 EXERCISE
# ==================================================
