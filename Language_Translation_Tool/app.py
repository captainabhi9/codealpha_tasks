import streamlit as st
import json
import os
from translator import translate_text
import streamlit.components.v1 as components

# 1. Page Configuration
st.set_page_config(
    page_title="CodeAlpha Language Translator",
    page_icon="🌍",
    layout="centered"
)

# 2. History Storage
HISTORY_FILE = "translation_history.json"


def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            st.session_state.history,
            file,
            indent=4,
            ensure_ascii=False
        )


# 3. Initialize Session State
if "history" not in st.session_state:
    st.session_state.history = load_history()

if "translated_result" not in st.session_state:
    st.session_state.translated_result = ""

if "input_text" not in st.session_state:
    st.session_state.input_text = ""

if "source" not in st.session_state:
    st.session_state.source = "English"

if "target" not in st.session_state:
    st.session_state.target = "Hindi"



# 4. Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

h1 {
    color: #2563eb;
    text-align: center;
    font-weight: bold;
}

h2, h3 {
    color: #1e3a8a;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
    transform: scale(1.02);
}

.stTextArea textarea {
    border-radius: 10px;
    border: 1px solid #cbd5e1;
}

.stDownloadButton > button {
    background-color: #16a34a;
    color: white;
    border-radius: 10px;
    font-weight: bold;
    height: 45px;
}

.stDownloadButton > button:hover {
    background-color: #15803d;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# 5. Application Heading
st.title("🌍 Language Translator")

st.markdown(
    "<p style='text-align:center; color:gray;'>"
    "Break language barriers with instant translation 🌍"
    "</p>",
    unsafe_allow_html=True
)

# 6. Supported Languages
languages = {
    "English": "en-GB",
    "Hindi": "hi-IN",
    "French": "fr-FR",
    "Spanish": "es-ES",
    "German": "de-DE",
    "Japanese": "ja-JP",
    "Chinese": "zh-CN",
    "Arabic": "ar-SA"
}


# 7. Language Swap Function
def swap_languages():
    old_source = st.session_state.source
    st.session_state.source = st.session_state.target
    st.session_state.target = old_source
# Clear Input and Output Function
def clear_input_output():
    st.session_state.input_text = ""
    st.session_state.translated_result = ""

# 8. Language Selection
col1, col2, col3 = st.columns([2, 1, 2])

with col1:
    source = st.selectbox(
        "From Language",
        list(languages.keys()),
        key="source"
    )

with col2:
    st.write("")
    st.write("")
    st.button("🔄 Swap", on_click=swap_languages)

with col3:
    target = st.selectbox(
        "To Language",
        list(languages.keys()),
        key="target"
    )



# 9. User Input
user_text = st.text_area(
    "Enter text to translate:",
    placeholder="Type something here...",
    height=150,
    key="input_text"
)

# Character Counter
character_count = len(user_text)

st.caption(f"📝 Characters: {character_count}")



# 10. Translation Button
if st.button("Translate 🚀", use_container_width=True):

    if not user_text.strip():
        st.warning("Please enter some text!")

    elif source == target:
        st.warning("Please select two different languages.")

    else:
        with st.spinner("Translating..."):
            result = translate_text(
                user_text,
                languages[source],
                languages[target]
            )

        if result.startswith("Translation Error:"):
            st.error(result)
            st.session_state.translated_result = ""

        else:
            st.success("Translation Successful!")

            st.session_state.translated_result = result

            st.session_state.history.append({
                "Source": source,
                "Target": target,
                "Original Text": user_text,
                "Translated Text": result
            })

            save_history()


# 11. Display Translation Result
if st.session_state.translated_result:

    st.subheader("Translated Text")

    st.text_area(
        "Your Translation:",
        value=st.session_state.translated_result,
        height=150,
        disabled=True
    )

    st.download_button(
        label="📥 Download Translation",
        data=st.session_state.translated_result,
        file_name="translated_text.txt",
        mime="text/plain",
        use_container_width=True
    )
    components.html(
    f"""
    <button onclick="copyText()"
    style="
        background-color:#2563eb;
        color:white;
        padding:12px 20px;
        border:none;
        border-radius:10px;
        cursor:pointer;
        font-weight:bold;
        width:100%;
    ">
    📋 Copy Translation
    </button>

    <script>
    function copyText() {{
        const text = {st.session_state.translated_result!r};

        navigator.clipboard.writeText(text).then(() => {{
            alert("Translation copied successfully!");
        }}).catch(() => {{
            alert("Unable to copy translation.");
        }});
    }}
    </script>
    """,
    height=60
)
    st.code(
    st.session_state.translated_result,
    language=None
)

st.button(
    "📋 Copy Translation",
    on_click=lambda: st.write("Translation ready to copy!")
)

# 12. Clear Input and Output
st.button(
    "🧹 Clear Input/Output",
    on_click=clear_input_output
)


# 13. Translation History

# 13. Translation History
st.markdown("---")
st.subheader("📜 Translation History")

if st.session_state.history:

    col1, col2 = st.columns([3, 1])

    with col1:
        st.write(f"Total Translations: {len(st.session_state.history)}")

    with col2:
        if st.button("🗑️ Clear History"):
            st.session_state.history.clear()
            save_history()
            st.rerun()

    for index, item in enumerate(reversed(st.session_state.history), 1):

        with st.container(border=True):

            st.markdown(
                f"**{index}. {item['Source']} → {item['Target']}**"
            )

            st.caption("Original Text")
            st.write(item["Original Text"])

            st.caption("Translated Text")
            st.write(item["Translated Text"])

else:
    st.info("No translation history available.")

# 14. Footer
st.markdown("---")
st.caption("Developed as part of CodeAlpha AI Internship")
