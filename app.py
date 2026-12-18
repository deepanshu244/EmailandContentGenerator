import streamlit as st
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory


load_dotenv()


llm = ChatGroq(
    model_name="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY")
)

@st.cache_resource
def get_history_store():
    return {}

his = get_history_store()

def session_history(session_id):
    if session_id not in his:
        his[session_id] = InMemoryChatMessageHistory()

    return his[session_id]

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Use the conversation history to answer questions accurately."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])


chain = prompt | llm | StrOutputParser()


history = RunnableWithMessageHistory(
    chain,
    session_history,
    input_messages_key="question",
    history_messages_key="chat_history"
)


def generate_response(question, session_id):

    response = history.invoke(
        {"question": question},
        config={"configurable": {"session_id": session_id}}
    )

    return response








































































# # Streamlit UI
# st.title("Q&A Chatbot with Conversation History")


# if "session_id" not in st.session_state:
#     st.session_state.session_id = str(uuid.uuid4())

# if "messages" not in st.session_state:
#     st.session_state.messages = []


# for message in st.session_state.messages:
#     with st.chat_message(message["role"]):
#         st.markdown(message["content"])


# user_input = st.chat_input("Ask your question...")

# if user_input:
#     with st.chat_message("user"):
#         st.markdown(user_input)

#     st.session_state.messages.append({
#         "role": "user",
#         "content": user_input
#     })

#     with st.chat_message("assistant"):
#         with st.spinner("Thinking..."):
#             answer = generate_response(
#                 user_input,
#                 st.session_state.session_id
#             )

#         st.markdown(answer)

#     st.session_state.messages.append({
#         "role": "assistant",
#         "content": answer
#     })
