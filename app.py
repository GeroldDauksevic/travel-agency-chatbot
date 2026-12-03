
import streamlit as st
from chatbot import get_answer, load_faq


st.set_page_config(
    page_title="TravelGo Chatbot",
    page_icon="✈️",
    layout="centered"
)

data = load_faq()

st.title("✈️ TravelGo")
st.caption("Your personal travel assistant")

st.write(
    "Ask me about booking, cancellation, "
    "payments, travel insurance or baggage."
)


def reset_chat():
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Welcome to TravelGo. "
                       "How can I help you today?"
        }
    ]


if "messages" not in st.session_state:
    reset_chat()


def send_message(question):
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    answer = get_answer(question)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )


with st.sidebar:
    st.header("Frequently Asked Questions")

    for intent, item in data["faq"].items():
        st.button(
            item["question"],
            key=intent,
            on_click=send_message,
            args=(item["question"],)
        )

    st.divider()

    st.button(
        "Clear chat",
        on_click=reset_chat
    )

    st.divider()

    st.info("Rule-based NLP chatbot")

    st.caption(data["source"])


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


question = st.chat_input("Ask your question...")

if question:
    send_message(question)
    st.rerun()
