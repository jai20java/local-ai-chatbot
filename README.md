# CPT-4 – Local AI Chatbot 🤖

**A privacy-focused AI chatbot powered by a locally running Large Language Model (LLM).**

CPT-4 is a local AI chatbot built using Python, FastAPI, Ollama, and Gemma 3:1B. It allows users to interact with an AI model directly on their local machine without depending on cloud-based AI APIs.

The application provides a web-based chat interface, backend API communication, input validation, and exception handling.

## 🚀 Features

- **Local AI Inference:** Runs Gemma 3:1B locally using Ollama.
- **Privacy Focused:** User prompts are processed through the locally running model.
- **FastAPI Backend:** Provides REST API endpoints for chatbot communication.
- **Pydantic Validation:** Validates user inputs and rejects invalid data.
- **Asynchronous Communication:** Uses HTTPX AsyncClient to communicate with Ollama.
- **Exception Handling:** Handles connection errors, request timeouts, and model errors.
- **Interactive UI:** Provides a modern dark-themed chatbot interface.
- **Input Validation:** Handles empty questions, numeric-only inputs, and maximum character limits.
- **API Documentation:** Includes interactive Swagger UI through FastAPI.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| Pydantic | Request validation |
| HTTPX | Asynchronous HTTP communication |
| Ollama | Local LLM runtime |
| Gemma 3:1B | AI language model |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interactions |
| Uvicorn | ASGI server |

## 🏗️ System Architecture

```text
              USER
                |
                v
       FRONTEND (HTML/CSS/JS)
                |
                | JSON Request
                v
          FASTAPI BACKEND
                |
                v
       PYDANTIC VALIDATION
                |
                v
          HTTPX CLIENT
                |
                | HTTP POST
                v
           OLLAMA API
                |
                v
          GEMMA 3:1B
                |
                | AI Generated Response
                v
           OLLAMA API
                |
                v
          FASTAPI BACKEND
                |
                | JSON Response
                v
             FRONTEND
                |
                v
          DISPLAY ANSWER
```

## 📁 Project Structure

```text
CPT-4-Local-AI-Chatbot/
│
├── main.py
│
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── requirements.txt
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd CPT-4-Local-AI-Chatbot
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment on macOS:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

https://ollama.com/

Install and open the Ollama application.

### 5. Download the AI Model

```bash
ollama pull gemma3:1b
```

Verify the installed model:

```bash
ollama list
```

### 6. Start the FastAPI Application

```bash
uvicorn main:app --reload
```

The application will be available at:

**Chatbot Interface:**
http://127.0.0.1:8000/

**Swagger API Documentation:**
http://127.0.0.1:8000/docs

## 🔌 API Documentation

### POST – `/ask`

This endpoint accepts a user question and returns an AI-generated response.

**Request Body:**

```json
{
    "question": "What is Artificial Intelligence?"
}
```

**Successful Response:**

```json
{
    "success": true,
    "question": "What is Artificial Intelligence?",
    "answer": "Artificial Intelligence is...",
    "model": "gemma3:1b"
}
```

### Validation Rules

- Question must be a string.
- Empty questions are rejected.
- Whitespace-only questions are rejected.
- Numeric-only questions are rejected.
- Maximum question length is 2,000 characters.

### Error Handling

| HTTP Status | Description |
|---|---|
| 200 | Successful response |
| 422 | Invalid request or validation error |
| 502 | Ollama returned an error or invalid response |
| 503 | Ollama connection failure |
| 504 | Model response timeout |

## 🧠 Ollama Configuration

The application communicates with Ollama through its local chat API.

```python
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "gemma3:1b"
```

### Model Generation Parameters

| Parameter | Value | Purpose |
|---|---|---|
| Temperature | 0.3 | Controls response randomness |
| Top P | 0.9 | Probability-based token sampling |
| Top K | 40 | Limits candidate tokens |
| Stream | False | Returns the complete response |

## 🔄 How It Works

1. The user enters a question in the chatbot interface.
2. JavaScript converts the question into JSON.
3. FastAPI receives the request.
4. Pydantic validates the incoming data.
5. HTTPX sends the request to Ollama.
6. Ollama executes the Gemma 3:1B model.
7. The model generates an AI response.
8. FastAPI extracts the response and returns JSON.
9. JavaScript displays the answer in the chatbot interface.

## 🔐 Privacy and Local Processing

CPT-4 uses a locally running Ollama model for inference.

- No external cloud-based LLM API is required.
- Prompts are sent to the local Ollama service.
- AI inference runs on the local machine.
- Internet access is needed to download the model and dependencies initially, but not for normal local inference.

## 🎯 Project Objective

The primary objective of this project is to understand and implement local Large Language Model integration with Python backend technologies.

It demonstrates how to:

- Run an LLM locally.
- Integrate Ollama with Python.
- Develop REST APIs using FastAPI.
- Validate incoming data using Pydantic.
- Perform asynchronous HTTP communication.
- Handle backend and connection exceptions.
- Build a frontend for interacting with a local AI model.

## 👨‍💻 Developed With

**CPT-4 – Local Intelligence**

Built using Python, FastAPI, Ollama, and Gemma 3:1B.

*Exploring local AI, privacy-focused inference, and backend integration.*
