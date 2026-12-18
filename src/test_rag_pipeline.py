
from src.pdf_processor import extract_pdf_content
from src.rag_pipeline import FinancialRAGPipeline


def main():

    pdf_path = "data/bajaj_finance_annual_report.pdf"

    # Test on selected financial statement pages
    target_pages = [226, 228, 368, 370]

    print("\nStep 1: Extracting PDF pages...")

    pages = extract_pdf_content(pdf_path, target_pages)

    print(f"Pages extracted: {len(pages)}")

    print("\nStep 2: Initializing RAG pipeline...")

    rag = FinancialRAGPipeline(
        chunk_size=1000,
        chunk_overlap=200
    )

    print("\nStep 3: Creating text chunks...")

    chunks = rag.create_chunks(pages)

    print(f"Total chunks created: {len(chunks)}")

    print("\nStep 4: Building FAISS vector index...")

    rag.build_vector_index()

    print("\nStep 5: Testing document retrieval...")

    question = "What was the total assets of Bajaj Finance in FY2025?"

    results = rag.retrieve(question, top_k=3)

    print(f"\nQuestion: {question}")

    for i, result in enumerate(results, start=1):

        print(f"\nResult {i}")
        print(f"Page: {result['page']}")
        print(f"Similarity: {result['similarity_score']:.4f}")
        print(f"Text: {result['text'][:500]}")

    print("\nStep 6: Saving vector index...")

    rag.save_index()

    print("\nRAG pipeline test completed!")


if __name__ == "__main__":
    main()
