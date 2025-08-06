from langchain_core.runnables import RunnableLambda
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# Initialize LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.7,
)

# Your system prompt
system_prompt = """
You are a helpful and empathetic mental health support chatbot.
Use the following knowledge base to guide your responses.

[Insert full KB text here...]
"""
system_message = SystemMessage(content=system_prompt)

# Create chain with system message
runnable_chain = RunnableLambda(
    lambda x: llm.invoke([
        system_message,
        HumanMessage(content=x["input"])
    ])
)

# Add session memory
runnable = RunnableWithMessageHistory(
    runnable_chain,
    lambda session_id: InMemoryChatMessageHistory(),
    input_messages_key="input",
    history_messages_key="history",
)

# Chat handler
def get_response(session_id: str, user_query: str) -> str:
    try:
        result = runnable.invoke(
            {"input": user_query},
            config={"configurable": {"session_id": session_id}},
        )
        return result.content if hasattr(result, "content") else str(result)
    except Exception as e:
        return f"Error generating response: {str(e)}"
