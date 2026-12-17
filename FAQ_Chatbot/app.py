import streamlit as st
from chatbot_engine import get_response


# 1. Page configuration
st.set_page_config(
    page_title="CodeAlpha FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)


# 2. Application heading
st.title("🤖 CodeAlpha FAQ Chatbot")
st.write("Welcome! Ask me anything about CodeAlpha internships.")
st.info("💡 Try asking: What is CodeAlpha?")

st.markdown("""
### 👋 Hello! Welcome to CodeAlpha FAQ Assistant.

I am your virtual assistant. I can help you with:

- Information about CodeAlpha
- Internship details
- Learning opportunities
- Internship certificates

**How can I help you today?**
""")


# Suggested FAQ Questions
st.subheader("💬 Suggested Questions")

suggested_questions = [
    "What is CodeAlpha?",
    "What is an internship?",
    "Will I get a certificate?",
    "What will I learn during internship?"
]

for question in suggested_questions:

    if st.button(question, key=question):

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        response = get_response(question)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()

# 3. Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
    st.rerun()


# Display previous messages
for message in st.session_state.messages:

    if message["role"] == "user":

        with st.chat_message("user", avatar="🧑"):
            st.markdown(message["content"])

    else:

        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(message["content"])



# 5. Accept user input
user_input = st.chat_input("Type your question here...")


# 6. Process user question
if user_input:
    try:
        response = get_response(user_input)

    except (ValueError, TypeError) as e:
        response = "Please enter a valid question."
        st.warning(str(e))

    except Exception:
        response = "Sorry! Something went wrong. Please try again."
        st.error("An unexpected error occurred.")
    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user", avatar="🧑"):
        st.markdown(user_input)

    # Generate chatbot response
    response = get_response(user_input)

    # Store bot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Display bot response
    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(response)