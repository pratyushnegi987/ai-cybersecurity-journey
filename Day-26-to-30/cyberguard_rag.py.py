# ============================================================
# DAYS 26-30
# CYBERGUARD RAG SIMULATOR
# ============================================================


# ------------------------------------------------------------
# DAY 26
# CYBERSECURITY KNOWLEDGE BASE
# ------------------------------------------------------------

knowledge_base = [

    {
        "topic": "sql injection",
        "content": """
SQL injection happens when untrusted input is included
in a database query in an unsafe way.

Important defenses include parameterized queries,
prepared statements, input validation, and using
least-privilege database accounts.
"""
    },

    {
        "topic": "phishing",
        "content": """
Phishing is a social engineering attack where an
attacker attempts to trick a user into revealing
sensitive information or performing a dangerous action.

Defenses include user awareness, email filtering,
multi-factor authentication, and verifying suspicious
messages.
"""
    },

    {
        "topic": "cross site scripting",
        "content": """
Cross-site scripting (XSS) occurs when untrusted content
is executed as script in a user's browser.

Defenses include contextual output encoding,
input validation, Content Security Policy, and avoiding
unsafe DOM operations.
"""
    },

    {
        "topic": "kerberos",
        "content": """
Kerberos is a network authentication protocol.

It uses tickets, authenticators and time-based information.
Timestamps and replay detection help protect against
replay attacks. Systems using Kerberos therefore require
reasonably synchronized clocks.
"""
    },

    {
        "topic": "ransomware",
        "content": """
Ransomware is malware designed to deny access to data,
commonly by encrypting files and demanding payment.

Defenses include reliable backups, patching,
endpoint protection, least privilege, network segmentation,
and security awareness.
"""
    }
]


# ------------------------------------------------------------
# DAY 27
# SIMPLE RETRIEVAL FUNCTION
# ------------------------------------------------------------

def retrieve_information(question):

    question = question.lower()

    relevant_information = []


    for document in knowledge_base:

        topic = document["topic"]

        # Check whether the topic appears in the question

        if topic in question:

            relevant_information.append(
                document["content"]
            )


    return relevant_information


# ------------------------------------------------------------
# DAY 28
# BUILD CONTEXT
# ------------------------------------------------------------

def build_context(retrieved_documents):

    if len(retrieved_documents) == 0:

        return "No relevant information was found."


    context = ""


    for document in retrieved_documents:

        context += document
        context += "\n"


    return context


# ------------------------------------------------------------
# DAY 29
# BUILD GROUNDED AI PROMPT
# ------------------------------------------------------------

def create_grounded_prompt(question, context):

    prompt = f"""
ROLE:
You are a defensive cybersecurity assistant.

CONTEXT:
Use the following cybersecurity information to answer
the user's question.

------------------------------
{context}
------------------------------

USER QUESTION:
{question}

TASK:
Answer the question using the provided context.

CONSTRAINTS:

1. Use simple and clear language.
2. Base the answer on the provided context.
3. Do not invent information that is not supported
   by the context.
4. If the context does not contain enough information,
   clearly say that more information is required.

OUTPUT:

1. Short Answer
2. Explanation
3. Defensive Recommendations
"""

    return prompt


# ------------------------------------------------------------
# DAY 30
# MAIN CYBERGUARD RAG APPLICATION
# ------------------------------------------------------------

print("=" * 50)

print("        CYBERGUARD RAG ASSISTANT")

print("=" * 50)


while True:

    print("\nAsk a cybersecurity question.")

    print("Type 'exit' to close CyberGuard.")


    question = input("\nQuestion: ").strip()


    # Exit program

    if question.lower() == "exit":

        print("\nClosing CyberGuard...")

        break


    # --------------------------------
    # RETRIEVE INFORMATION
    # --------------------------------

    retrieved_documents = retrieve_information(
        question
    )


    # --------------------------------
    # CHECK RETRIEVAL
    # --------------------------------

    if len(retrieved_documents) == 0:

        print(
            "\nCyberGuard could not find "
            "relevant information."
        )

        continue


    # --------------------------------
    # BUILD CONTEXT
    # --------------------------------

    context = build_context(
        retrieved_documents
    )


    # --------------------------------
    # CREATE GROUNDED PROMPT
    # --------------------------------

    prompt = create_grounded_prompt(
        question,
        context
    )


    # --------------------------------
    # DISPLAY RETRIEVED INFORMATION
    # --------------------------------

    print("\n" + "=" * 50)

    print("RETRIEVED INFORMATION")

    print("=" * 50)

    print(context)


    # --------------------------------
    # DISPLAY AI PROMPT
    # --------------------------------

    print("\n" + "=" * 50)

    print("GROUNDED AI PROMPT")

    print("=" * 50)

    print(prompt)


    print(
        "\nNext step: Send this grounded prompt "
        "to an LLM API."
    )