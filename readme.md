# Intent-Based Assessment Orchestrator

## Project Overview

The **Intent-Based Assessment Orchestrator** is a Python-based web application built using Streamlit. It helps users generate a topic-specific assessment by entering a request in natural language.

The application identifies the requested programming or technical topic, difficulty level, and number of questions. It then filters the available question dataset and displays matching assessment questions.

This version uses rule-based intent extraction and a CSV dataset. It does not require OpenAI API calls or paid API credits.

## Features

- **Natural-language input:** Enter an assessment request in simple language.
- **Topic detection:** Supports topics configured in the application, such as Python, Java, JavaScript, React, SQL, HTML, CSS, C++, C#, Data Structures, Machine Learning, Operating Systems, and DBMS.
- **Difficulty detection:** Select Easy, Medium, or Hard through the request.
- **Question count extraction:** Specify how many questions you need.
- **Dataset filtering:** Retrieves questions that match the requested topic and difficulty.
- **Assessment preview:** Displays the generated set of questions in the web interface.
- **CSV download:** Download the generated assessment for later use.
- **No paid API dependency:** Uses local rule-based processing instead of calling an external AI API.

## Technologies Used

- Python
- Streamlit
- Pandas
- CSV dataset

## Project Structure

```text
HackerRank_Project/
├── app.py
├── question.csv
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

The `.venv/` virtual environment is created locally and is not included in the Git repository. Secret files such as `secrets.toml` must not be committed.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd HackerRank_Project
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual URL of your GitHub repository.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install streamlit pandas
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Streamlit will provide a local URL, usually `http://localhost:8501`, where you can access the application.

## Dataset

The application uses `question.csv` to store the assessment questions. Keep the dataset in the project root directory and preserve the column names and format expected by `app.py`.

## How to Use

1. Open the application in your browser.
2. Enter a request specifying the topic, difficulty level, and number of questions.
3. Submit the request.
4. Review the questions that match your requirements.
5. Download the assessment as a CSV file if needed.

## Benefits

- Reduces manual effort in preparing assessments.
- Helps organize questions by technical topic and difficulty.
- Provides a simple interface for generating question sets.
- Supports exporting assessments for reuse.
- Runs without paid external AI API calls.

## Limitations

The application uses rule-based text processing and the questions available in the CSV dataset. It does not have the flexible understanding of a full language model, and results depend on the configured topic aliases, supported difficulty keywords, dataset contents, and expected input format.

## Future Enhancements

- Add more topics and questions.
- Improve natural-language intent detection.
- Add assessment history and additional export formats.
- Introduce user authentication and assessment management.

## License

This project is intended for educational and demonstration purposes.
