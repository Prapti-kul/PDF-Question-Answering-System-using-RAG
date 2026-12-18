
from src.rag_pipeline import FinancialRAGPipeline
from src.financial_analyzer import FinancialAnalyzer


def main():

    print("\n========== FINANCIAL RAG QUESTION ANSWERING ==========")

    # Step 1: Load existing RAG pipeline
    print("\nStep 1: Loading RAG pipeline...")

    rag = FinancialRAGPipeline()

    # Step 2: Load saved FAISS index
    print("\nStep 2: Loading FAISS vector index...")

    rag.load_index()

    print(f"Total chunks loaded: {len(rag.chunks)}")

    # Step 3: Initialize Llama 3
    print("\nStep 3: Initializing Llama 3...")

    analyzer = FinancialAnalyzer(model="llama3")

    # Step 4: Ask financial question
    question = (
        "What were Bajaj Finance Limited's "
        "consolidated total assets in FY2025?"
    )

    print(f"\nQuestion: {question}")

    # Step 5: Retrieve relevant document chunks
    print("\nStep 4: Retrieving relevant information...")

    retrieved_chunks = rag.retrieve(question, top_k=4)

    for i, chunk in enumerate(retrieved_chunks, start=1):

        print(f"\nRetrieved Chunk {i}")
        print(f"Source: {chunk['source']}")
        print(f"PDF Page: {chunk['page']}")
        print(f"Similarity: {chunk['similarity_score']:.4f}")

    # Step 6: Generate answer using Llama 3
    print("\nStep 5: Generating answer using Llama 3...")

    answer = analyzer.generate_answer(
        question,
        retrieved_chunks
    )

    print("\n========== GENERATED ANSWER ==========")
    print(answer)

    print("\n========== TEST COMPLETED ==========")


if __name__ == "__main__":
    main()
