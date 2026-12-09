from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA

load_dotenv()

llm = ChatNVIDIA(
    model="nvidia/nemotron-3.5-bolt-e4b"
)

response = llm.invoke("What is LangChain?")

print(response.content)





