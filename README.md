# MCQ Generator with LangChain & Llama3

This project is an MCQ (Multiple Choice Question) Generator web application powered by LangChain, Llama3, and Streamlit. Upload your study material (PDF or TXT), specify your requirements, and instantly generate high-quality MCQs with expert review.

---

## Features

- **Automated MCQ Generation:** Upload a PDF or TXT file and generate a quiz with customizable number of questions, subject, and tone.
- **Expert Review:** Each quiz is evaluated for complexity and appropriateness, with suggestions for improvement.
- **LangChain & Llama3:** Utilizes advanced LLMs for question generation and review.
- **Streamlit Web App:** Simple, interactive web interface for seamless user experience.
- **Tabular Output:** MCQs are displayed in a table with choices and correct answers, plus a review summary.

---

## How It Works

1. **Upload Material:** Upload a PDF or TXT file containing your study content.
2. **Set Parameters:** Choose the number of MCQs, subject, and desired tone/complexity.
3. **Generate Quiz:** The app uses Llama3 (via LangChain) to generate MCQs and reviews them for quality.
4. **View Results:** MCQs are displayed in a table, along with an expert review.

---

## Project Structure

- `streamlit_app.py` — Main Streamlit app, handles UI, file upload, and MCQ generation logic.
- `src/mcqgenerator/MCQGenerator.py` — Core logic for MCQ generation and review using LLMs.
- `src/mcqgenerator/utils.py` — Utility functions for file reading and data formatting.
- `src/mcqgenerator/logger.py` — Logging utilities.
- `requirements.txt` — Python dependencies.
- `Response.json` — Template for expected MCQ JSON output.
- `data.txt` — Example input data.

---

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone git@github.com:45Harry/MCQ_Generator.git
   cd MCQ_Generator
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(If requirements.txt is empty, install: streamlit, langchain, pandas, python-dotenv, PyPDF2, and any LLM provider packages you use)*

3. **Set up API Keys:**
   - Create a `.env` file in the project root with your LLM provider API key:
     ```
     GROQ_API_KEY=your_groq_api_key
     ```

4. **Run the app:**
   ```bash
   streamlit run streamlit_app.py
   ```
   - Access the app at the local URL provided by Streamlit.

---

## Example Usage

- Upload a PDF or TXT file with study material.
- Set the number of MCQs, subject, and tone (e.g., "simple", "analytical").
- Click "Create MCQs" to generate and review your quiz.

---

## License

This project is licensed under the MIT License.