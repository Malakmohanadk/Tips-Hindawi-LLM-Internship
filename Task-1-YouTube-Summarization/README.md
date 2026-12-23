# Task 1: YouTube Video Summarization

## Overview
This task focuses on building a YouTube video summarization pipeline using Hugging Face Transformers.

## Objectives
- Extract video transcripts from YouTube videos.
- Split long transcripts into smaller chunks.
- Generate summaries for individual chunks.
- Combine chunk summaries into a final summary.

## Technologies Used
- Python
- Hugging Face Transformers
- BART (`facebook/bart-large-cnn`)
- YouTube Transcript API
- PyTorch
- Kaggle

## Workflow
1. Extract the YouTube video ID.
2. Retrieve the video transcript.
3. Split the transcript into chunks of 800 tokens.
4. Summarize each chunk using BART.
5. Combine the generated summaries.
6. Generate the final summary.

## Model
`facebook/bart-large-cnn`

## Results
The notebook successfully processed 19 transcript chunks and generated a final summary.

## Notebook
`Task-1-YouTube-Summarization.ipynb`

