import os
from dotenv import load_dotenv
from typing import Literal, Optional, Any
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from utils.config_loader import ConfigLoader

load_dotenv()


class ModelLoader(BaseModel):
    model_provider: Literal["groq", "google"] = "google"
    config: Optional[ConfigLoader] = Field(default=None, exclude=True)

    class Config:
        arbitrary_types_allowed = True

    def model_post_init(self, __context: Any) -> None:
        self.config = ConfigLoader()

    def load_llm(self):
        if self.model_provider == "google":
            print("Loading Google Gemini LLM")
            google_api_key = os.getenv("GOOGLE_API_KEY")
            model_name = self.config["llm"]["google"]["model_name"]
            llm = ChatGoogleGenerativeAI(model=model_name, google_api_key=google_api_key)

        elif self.model_provider == "groq":
            print("Loading Groq LLM")
            groq_api_key = os.getenv("GROQ_API_KEY")
            model_name = self.config["llm"]["groq"]["model_name"]
            llm = ChatGroq(api_key=groq_api_key, model=model_name)

        return llm
