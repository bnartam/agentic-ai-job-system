from langchain.chat_models import ChatOpenAI
from app.config import OPENAI_API_KEY

llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY)
