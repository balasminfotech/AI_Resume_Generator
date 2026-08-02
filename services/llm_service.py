from langchain_google_genai import ChatGoogleGenerativeAI
from config.config import GOOGLE_API_KEY, MODEL_NAME
from utils.logger import logger


class LLMService:

    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=MODEL_NAME,
            google_api_key=GOOGLE_API_KEY,
            temperature=0.3
        )

    def generate(self, prompt):
        try:
            response = self.llm.invoke(prompt)

            # Handle both string and block responses
            if isinstance(response.content, str):
                return response.content

            elif isinstance(response.content, list):
                return "\n".join(
                    item.get("text", "")
                    for item in response.content
                    if isinstance(item, dict)
                )

            return str(response.content)

        except Exception as e:
            logger.error(f"LLM Error: {e}")
            raise