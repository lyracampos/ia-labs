from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

system = ("system", "You are a helpful assistant that can answer questions about the weather in a {style} style.")
user = ("user", "{question}")

chat_prompt = ChatPromptTemplate([system, user])

message = chat_prompt.format_messages(style="funny", question="What is the weather in Tokyo?")

for msg in message:
    print(f"{msg.type}: {msg.content}")

model = ChatOpenAI(model="gpt-5-mini", temperature=0.5)
response = model.invoke(message)
print(response.content)