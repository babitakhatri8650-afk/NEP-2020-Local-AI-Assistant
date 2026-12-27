
import ollama

from src.vector_store import search_document

MODEL_NAME = "llama3.2:1b"


def generate_answer(question):

    # Step 1: Retrieve relevant passages from FAISS
    results = search_document(question, top_k=2)

    if not results:
        return "The document does not contain enough information to answer this question."

    # Step 2: Prepare context with page numbers
    context = ""

    for result in results:
        context += (
            f"\n[Page {result['page_number']}]\n"
            f"{result['text']}\n"
        )

    # Step 3: Create instructions for the AI model
    prompt = f"""
You are an assistant that answers questions using the
National Education Policy 2020 document.

Follow these rules:
1. Answer using only the provided document context.
2. Do not use outside knowledge.
3. Mention the source page number in your answer.
4. If the answer is not available in the context,
   clearly say that the document does not provide
   enough information.
5. Do not invent facts or page numbers.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # Step 4: Generate answer using Ollama
    response = ollama.chat(
    model=MODEL_NAME,
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    options={
        "temperature": 0,
        "num_predict": 150
    },
    keep_alive="10m"
)

# Step 5: Test the RAG pipeline
if __name__ == "__main__":

    print("NEP 2020 Local AI Assistant")
    print("---------------------------")

    while True:

        question = input("\nEnter your question (or type exit): ")

        if question.lower().strip() == "exit":
            print("Thank you for using the assistant!")
            break

        answer = generate_answer(question)

        print("\nAI ANSWER:")
        print(answer)
