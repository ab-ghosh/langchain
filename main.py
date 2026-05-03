from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_tavily import TavilySearch

llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")
tools = [TavilySearch()]
agent = create_agent(
    model=llm,
    tools=tools,
)


def main():
    print("Hello from langchain!")
    result = agent.invoke({"messages": HumanMessage(content="Search top 3 job openings in india for golang developers")})
    print(result)


if __name__ == "__main__":
    main()
