from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
from langchain_community.tools.tavily_search import TavilySearchResults
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")
# result = llm.invoke("What is the capital of Telangana?")
# print(result)
# print(result.content)
searchTool = TavilySearchResults(search_depth="basic")
agent = create_react_agent(model=llm, tools=[searchTool])
result = agent.invoke({"messages": [{"role": "user", "content": "Give me a tweet about Todays weather in Banglore"}]})
print(result["messages"][-1].content)