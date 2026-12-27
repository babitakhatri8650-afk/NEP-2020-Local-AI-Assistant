# NEP 2020 – Local AI Assistant using RAG

## 1. Project Overview

This project is a locally running AI-powered document assistant built using Retrieval-Augmented Generation (RAG).

It allows users to ask questions about the National Education Policy (NEP) 2020 document and receive answers based on its content, along with relevant page references.

The system uses an open-source language model through Ollama, semantic search, and a FAISS vector database. No paid cloud AI API is required.

## 2. Objectives

- Build a local AI assistant using an open-source language model.
- Retrieve relevant information from a document containing more than 40 pages.
- Generate document-grounded answers with page references.
- Handle questions that cannot be answered from the document.
- Evaluate answer quality, response time, and hallucination behaviour.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Ollama | Run local language models |
| Llama 3.2 (1B) | Answer generation |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Streamlit | Web application interface |
| PyPDF | PDF text extraction |
| Pandas / NumPy | Data processing |

## 4. Project Architecture

1. PDF document loading and text extraction.
2. Text splitting into smaller chunks.
3. Embedding generation using Sentence Transformers.
4. Storage of embeddings in the FAISS vector database.
5. Retrieval of relevant passages for user questions.
6. Answer generation using the local Llama model.
7. Display of answers and source page references.

## 5. Project Structure

```text
Reducate_AI_Assignment/
│
├── app.py
├── run_evaluation.py
├── requirements.txt
├── README.md
│
├── data/
│   └── documents/
│       └── NEP_2020.pdf
│
├── src/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── vector_store.py
│   └── rag.py
│
├── evaluation/
│   └── evaluation_results.csv
│
└── outputs/
    ├── nep_index.faiss
    └── nep_metadata.json
```

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone git clone https://github.com/babitakhatri8650-afk/NEP-2020-Local-AI-Assistant.git
cd Reducate_AI_Assignment
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install and run the local model

Install Ollama and download the model:

```bash
ollama pull llama3.2:1b
```

### Step 5: Run the application

```bash
python -m streamlit run app.py
```

## 7. Evaluation

The system is evaluated using 25 questions:

- 10 Easy questions
- 10 Hard questions
- 5 Unanswerable questions

The evaluation script records:

- Generated answers
- Response time
- Retrieved page references
- Question category

Run the evaluation:

```bash
python run_evaluation.py
```

Results are saved in:

```text
evaluation/evaluation_results.csv
```

Accuracy and hallucination rate require manual verification against the source document.

## 8. Key Features

- Local AI processing.
- Document-based question answering.
- Semantic search using FAISS.
- Source page references.
- Handling of unanswerable questions.
- Interactive Streamlit interface.
- Automated evaluation logging.

## 9. Limitations

- Answer generation speed depends on available hardware.
- Retrieval quality depends on document extraction and chunking.
- Generated answers and citations require verification.
- The system is currently designed for one primary document.

## 10. Future Improvements

- Support multiple PDF documents.
- Improve retrieval accuracy.
- Add response-time and accuracy dashboards.
- Improve citation verification.
- Optimize local model performance.

## 11. AI Tools and Assistance Disclosure

AI assistance was used for guidance, debugging, code explanations, and documentation preparation during development.

The project uses the locally executed Llama 3.2 (1B) model for answer generation through Ollama.

All implementation details and generated outputs should be reviewed and understood by the developer.

## 12. Conclusion

This project demonstrates how a lightweight, locally running AI assistant can use Retrieval-Augmented Generation to answer questions from educational documents.

It combines semantic retrieval and local language generation to provide a practical document question-answering solution without requiring a paid cloud AI API.
