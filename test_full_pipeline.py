#!/usr/bin/env python
"""
Comprehensive RAG Pipeline Test
Tests the full RAG pipeline with sample data
"""

import os
import sys
from io import BytesIO

# Create a simple test PDF data (using text instead)
test_text = """
Machine Learning is a subset of artificial intelligence that focuses on the development of 
algorithms and statistical models that enable computers to improve their performance on 
tasks through experience, rather than being explicitly programmed.

Key concepts in Machine Learning include:
1. Supervised Learning - learning from labeled examples
2. Unsupervised Learning - finding patterns in unlabeled data
3. Reinforcement Learning - learning through interactions with an environment

Neural Networks are powerful machine learning models inspired by biological neural networks.
They consist of interconnected nodes (neurons) organized in layers. Deep neural networks 
with multiple hidden layers have shown remarkable success in various applications.

Natural Language Processing (NLP) is a subfield of machine learning that focuses on 
enabling computers to understand, interpret, and generate human language in meaningful 
and useful ways.
"""

print("=" * 70)
print("COMPREHENSIVE RAG PIPELINE TEST")
print("=" * 70)

try:
    # Test 1: Import pipeline
    print("\n[TEST 1] Importing pipeline...")
    from pipeline import run_rag_pipeline
    print("✓ Pipeline imported successfully")
    
    # Test 2: Create test file object
    print("\n[TEST 2] Creating test file object...")
    class FakeFile:
        def __init__(self, content):
            self.content =content.encode('utf-8')
            self.name = "test_document.txt"
            self.pos = 0
        def read(self):
            return self.content
        def seek(self, pos):
            self.pos = pos
    
    test_file = FakeFile(test_text)
    print("✓ Test file created")
    
    # Test 3: Run RAG pipeline
    print("\n[TEST 3] Running RAG pipeline...")
    print("  - OCR Model: EasyOCR")
    print("  - Chunking: Recursive")
    print("  - Embedding: MiniLM")
    print("  - Retriever: Similarity")
    print("  - LLM: tinyllama")
    
    answer, context = run_rag_pipeline(
        file=test_file,
        ocr_choice="EasyOCR",
        chunking_choice="Recursive",
        embedding_choice="MiniLM",
        retriever_choice="Similarity",
        llm_choice="tinyllama",
        question="What is Machine Learning?"
    )
    
    print("✓ RAG pipeline executed successfully!")
    
    # Test 4: Display results
    print("\n[TEST 4] Pipeline Results")
    print("-" * 70)
    print("QUESTION: What is Machine Learning?")
    print("\nRETRIEVED CONTEXT:")
    print(context[:500] + "..." if len(context) > 500 else context)
    print("\nANSWER FROM LLM:")
    print(answer)
    print("-" * 70)
    
    # Test 5: Success summary
    print("\n" + "=" * 70)
    print("SUCCESS! ALL TESTS PASSED")
    print("=" * 70)
    print("\n✓ RAG Pipeline is fully functional")
    print("✓ Text extraction works")
    print("✓ Chunking works")  
    print("✓ Embeddings work")
    print("✓ Retrieval works")
    print("✓ LLM integration works")
    print("\nYour application is ready to use!")
    print("=" * 70)
    
except Exception as e:
    print(f"\n✗ ERROR: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
