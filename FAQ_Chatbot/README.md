# CodeAlpha FAQ Chatbot

An NLP-based FAQ Chatbot developed using Python, NLTK, Scikit-learn, and Streamlit. The chatbot processes user questions and finds the most relevant FAQ using TF-IDF vectorization and Cosine Similarity.

## Features

- Interactive chatbot interface using Streamlit.
- NLP-based text preprocessing.
- Tokenization, stopword removal, and stemming using NLTK.
- TF-IDF vectorization for text representation.
- Cosine Similarity for matching user questions with FAQs.
- Intent detection and predefined responses.
- Handles unknown or unrelated questions.
- Suggested questions and chat history.
- FAQ dataset validation and error handling.

## Technologies Used

- Python
- NLTK
- Scikit-learn
- Streamlit
- JSON
- Git and GitHub

## Project Structure

```text
FAQ_Chatbot/
│
├── app.py
├── main.py
├── chatbot_engine.py
├── intents.json
├── test_chatbot.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/captainabhi9/CodeAlpha_FAQ_Chatbot.git
```

### 2. Navigate to the project folder

```bash
cd CodeAlpha_FAQ_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Download NLTK resources

```bash
python -m nltk.downloader punkt_tab stopwords wordnet omw-1.4
```

## Run the Chatbot

To launch the Streamlit web application:

```bash
streamlit run app.py
```

To run the command-line chatbot:

```bash
python main.py
```

## Run Tests

```bash
python test_chatbot.py
```

## How It Works

1. The user enters a question.
2. The chatbot preprocesses the input using NLTK.
3. TF-IDF converts the processed text into numerical vectors.
4. Cosine Similarity measures similarity between the input and stored FAQ patterns.
5. The chatbot identifies the best matching intent.
6. A predefined response is returned if a suitable match is found.

## Author

**Abhishek Dubey**

Developed as part of the CodeAlpha Python Programming Internship.

## Repository

[GitHub – CodeAlpha FAQ Chatbot](https://github.com/captainabhi9/CodeAlpha_FAQ_Chatbot)
