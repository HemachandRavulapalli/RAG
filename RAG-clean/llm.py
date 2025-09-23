# llm.py
# llm.py
import os
from dotenv import load_dotenv
from groq import Groq
from indexer import retrieve

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def answer_query(query, index, docs, k=3, model="llama-3.1-8b-instant"):
    """
    Retrieve relevant chunks and ask the LLM to answer.
    """
    # Step 1: Retrieve top-k chunks
    retrieved_chunks = retrieve(query, index, docs, k=k)
    context = "\n\n".join(retrieved_chunks)

    # Step 2: Build the LLM prompt
    prompt = f"""
You are a helpful assistant. 
Use the following context from the document to answer the user’s question.
If the answer is not in the context, say you don’t know.

Context:
{context}

Question: {query}
Answer:
"""

    # Step 3: Query Groq
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You answer based only on the provided context."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content.strip()