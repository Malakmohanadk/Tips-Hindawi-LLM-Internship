# Task 2: PDF Question Answering using RAG

## Overview

This task implements a Retrieval-Augmented Generation (RAG) pipeline that allows users to ask questions about information contained in a PDF document.

The system retrieves relevant text chunks from the document and uses a Large Language Model (LLM) to generate answers based on the retrieved context.

## Objectives

- Extract text from PDF documents.
- Split extracted text into smaller chunks.
- Generate vector embeddings for the text chunks.
- Store and search embeddings using FAISS.
- Retrieve relevant context based on user queries.
- Generate context-based answers using an LLM.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Mistral Nemo Instruct
- Sentence Transformers
- FAISS
- PyPDF2
- Retrieval-Augmented Generation (RAG)

## Models

**LLM:** `mistralai/Mistral-Nemo-Instruct-2407`

**Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2`

## Workflow

1. Load the PDF document.
2. Extract text using PyPDF2.
3. Split the extracted text into chunks with overlap.
4. Generate embeddings using Sentence Transformers.
5. Build a FAISS vector index.
6. Convert user questions into embeddings.
7. Retrieve the top relevant chunks.
8. Construct a prompt using the retrieved context and the question.
9. Generate answers using the Mistral model.

## Results

The notebook demonstrates semantic retrieval from PDF documents and context-based question answering.

It also compares direct LLM generation with a RAG-based approach and demonstrates how retrieved context can help ground generated answers.

## Notebook

`Task-2-PDF-Question-Answering-RAG.ipynb`
