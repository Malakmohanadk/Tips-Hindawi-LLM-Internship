# Task 3: CV Information Extraction using LLMs

## Overview

This task focuses on building an LLM-powered CV information extraction system using Mistral and LangChain.

The system takes CV content as input and extracts structured candidate information into JSON format.

## Objectives

- Extract candidate information from CV text.
- Design structured prompts for LLM-based extraction.
- Define output schemas using LangChain.
- Generate structured JSON responses.
- Parse and convert model outputs into Python dictionaries.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Mistral Nemo Instruct
- LangChain
- PromptTemplate
- StructuredOutputParser
- ResponseSchema
- Regular Expressions (re)
- JSON

## Model

`mistralai/Mistral-Nemo-Instruct-2407`

## Extracted Information

The system extracts:

- Full Name
- Email
- Education
- Skills
- Experience

## Workflow

1. Load the pretrained Mistral model and tokenizer.
2. Define response schemas for candidate information.
3. Create a structured extraction prompt using PromptTemplate.
4. Generate a response using the LLM.
5. Extract the JSON block from the generated response.
6. Parse the JSON using StructuredOutputParser.
7. Access the extracted information as a Python dictionary.

## Results

The notebook successfully extracted candidate information from the provided CV and converted the structured JSON response into a Python dictionary.

## Notebook

`Task-3-CV-Information-Extraction.ipynb`
