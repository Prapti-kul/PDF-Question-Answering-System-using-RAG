
import requests


class FinancialAnalyzer:

    def __init__(self, model="llama3", ollama_url="http://localhost:11434/api/generate"):

        self.model = model
        self.ollama_url = ollama_url

    def generate_answer(self, question, retrieved_chunks):
        """Generate a financial answer using retrieved PDF context."""

        if not retrieved_chunks:
            return "I could not find relevant information in the annual report."

        # Prepare context with source and page information
        context_parts = []

        for i, chunk in enumerate(retrieved_chunks, start=1):

            context_parts.append(
                f"Source {i}:\n"
                f"Document: {chunk['source']}\n"
                f"PDF Page: {chunk['page']}\n"
                f"Content:\n{chunk['text']}"
            )

        context = "\n\n".join(context_parts)

        prompt = f"""
You are a financial document analysis assistant.

Answer the user's question using ONLY the information
provided in the context below.

Rules:
1. Do not invent financial figures.
2. If the answer is not available in the context,
   clearly say that the information was not found.
3. Mention whether the figure is standalone or consolidated
   only when the context supports it.
4. Include the PDF page number as a source.
5. Use clear and professional language.
6. Do not confuse FY2025 with FY2024.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0
            }
        }

        try:

            response = requests.post(
                self.ollama_url,
                json=payload,
                timeout=180
            )

            response.raise_for_status()

            result = response.json()

            return result.get(
                "response",
                "No answer generated."
            ).strip()

        except requests.exceptions.RequestException as error:

            return f"Error connecting to Ollama: {error}"
