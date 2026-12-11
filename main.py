
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, StrictStr, Field, field_validator
import httpx


# Initialize FastAPI
app = FastAPI(title="Local AI Chatbot")


# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "gemma3:1b"


# ----------------------------------
# 1. PYDANTIC REQUEST VALIDATION
# ----------------------------------

class ChatRequest(BaseModel):

    question: StrictStr = Field(
        min_length=1,
        max_length=2000,
        description="Enter your question"
    )

    @field_validator("question", mode="before")
    @classmethod
    def validate_question(cls, value):

        # Check only string inputs here
        if isinstance(value, str):

            value = value.strip()

            # Check empty question
            if not value:
                raise ValueError("Question cannot be empty")

            # Reject numeric-only input
            if value.isdigit():
                raise ValueError(
                    "Please enter a valid question, not just a number"
                )

        return value


# ----------------------------------
# 2. CHAT API
# ----------------------------------

@app.post("/ask")
async def ask_question(request: ChatRequest):

    question = request.question

    # Prepare Ollama payload
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "stream": False,
        "options": {
            "temperature": 0.3,
            "top_p": 0.9,
            "top_k": 40
        }
    }

    # Communicate with Ollama
    try:

        async with httpx.AsyncClient(timeout=180.0) as client:

            response = await client.post(
                OLLAMA_URL,
                json=payload
            )

            response.raise_for_status()

            result = response.json()

            answer = result["message"]["content"]

            return {
                "success": True,
                "question": question,
                "answer": answer,
                "model": MODEL
            }

    # ----------------------------------
    # 3. EXCEPTION HANDLING
    # ----------------------------------

    except httpx.ConnectError:

        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama. Please start Ollama."
        )

    except httpx.TimeoutException:

        raise HTTPException(
            status_code=504,
            detail="Ollama took too long to respond. Please try again."
        )

    except httpx.HTTPStatusError:

        raise HTTPException(
            status_code=502,
            detail="Ollama returned an error. Check the model and server."
        )

    except (KeyError, ValueError):

        raise HTTPException(
            status_code=502,
            detail="Invalid response received from Ollama."
        )

    except httpx.RequestError:

        raise HTTPException(
            status_code=503,
            detail="Communication with Ollama failed."
        )


# ----------------------------------
# 4. SERVE FRONTEND
# ----------------------------------

app.mount(
    "/",
    StaticFiles(directory="static", html=True),
    name="static"
)
