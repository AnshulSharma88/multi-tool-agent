import os
from langchain_ollama import ChatOllama
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from agent.tools import calculator, greet_user, word_counter


def build_agent() -> AgentExecutor:
    """Builds and returns the tool calling agent executor."""

    llm = ChatOllama(
        model="llama3.1:latest",
        temperature=0,
        base_url="http://localhost:11434" #ollama runs locally on port 11434 by default
    )

    tools = [calculator, greet_user, word_counter]

    # Create a simple prompt for tool calling
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant. Use the available tools to answer questions."),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    agent = create_tool_calling_agent(llm, tools, prompt)

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=3,
        handle_parsing_errors=True
    )