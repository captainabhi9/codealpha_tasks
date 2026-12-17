# 🌍 Language Translator

A simple and user-friendly Language Translation Tool developed using Python and Streamlit as part of the CodeAlpha AI Internship.

## 📌 Project Overview

The Language Translator is a web-based application that allows users to translate text from one language to another.

It uses the Deep Translator Python library with the MyMemory translation service to provide translations through an interactive interface.

## ✨ Features

- Translate text between multiple languages.
- Support for English, Hindi, French, Spanish, German, Japanese, Chinese, and Arabic.
- Swap source and target languages.
- Character counter for input text.
- Copy translated text to clipboard.
- Download translated text as a TXT file.
- Translation history.
- Permanent history storage using JSON.
- Clear input and translated output.
- Clear translation history.
- Input validation and error handling.
- User-friendly interface with custom CSS.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Deep Translator | Translation library |
| MyMemory | Translation service |
| JSON | Permanent history storage |
| HTML | Clipboard copy component |
| CSS | Interface styling |

## 📂 Project Structure

```text
Language_Translation_Tool/
│
├── app.py
├── translator.py
├── test_translation.py
├── translation_history.json
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/captainabhi9/Language-Translation-Tool.git
```

### 2. Navigate to Project Directory

```bash
cd Language_Translation_Tool
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 🚀 How to Use

1. Launch the application.
2. Select the source language.
3. Select the target language.
4. Enter the text you want to translate.
5. Click the Translate button.
6. View the translated result.
7. Copy or download the translation.
8. Access previous translations from Translation History.

## 🧪 Testing

The application includes testing for:

- Different language combinations.
- Empty input validation.
- Same-language validation.
- Language swapping.
- Translation history.
- Download functionality.
- Copy functionality.
- Clear input and output.
- Error handling.

## 👨‍💻 Author

**Abhishek Dubey**

Developed as part of the **CodeAlpha AI Internship**.

---

⭐ If you find this project useful, feel free to explore and improve it!
