from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain.tools import Tool
from tools.db import get_personnel_by_name

# 1. Define the tool
personnel_tool = Tool(
    name="get_personnel_by_name",
    func=get_personnel_by_name,
    description="Useful for when you need to get the details of a person from the personnel database. The input should be the name of the person.",
)

tools = [personnel_tool]

# 2. Create the prompt
# Note: The `tools` and `tool_names` variables are automatically passed to the prompt
# and there is no need to add them to the prompt template.
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that can access a database of personnel."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
)

# 3. Create the model
llm = ChatOllama(model="qwen", temperature=0)

# 4. Create the agent
agent = create_tool_calling_agent(llm, tools, prompt)

# 5. Create the agent executor
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

def run_agent(query: str):
    """
    Runs the personnel agent with the given query.
    """
    return agent_executor.invoke({"input": query})
