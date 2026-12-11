from typing import Literal
from pydantic import BaseModel,Field

from app.models.llm import llm

class IntentClassifier(BaseModel):

    message_intent: Literal["chat","knowledge","code"] = Field(
        description="Classify the user's intent."
    )

def classify_intent(state) -> str:

    structured_llm = llm.with_structured_output(IntentClassifier)

    result = structured_llm.invoke([
        {
            "role": "system",
            "content": """
            Classify the user's message into one of these categories:

            chat:
            Normal conversation, greetings, casual questions.

            knowledge:
            Questions about understanding the project,
            reading code, or explaining existing code.

            code:
            Requests to create, modify, delete or append code/files.
            """
        },
        {
            "role": "user",
            "content": state["messages"][-1].content
        }
    ])

    return {
        "message_intent": result.message_intent
    }

