from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.1-8b-instant"
)

res = llm.invoke("Quem foi Alan Turing?")
print(res.content)