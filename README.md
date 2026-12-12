# Intent-Based Assessment Orchestrator

## Project Overview

The **Intent-Based Assessment Orchestrator** is a Python-based web application developed using Streamlit. It helps users generate technical assessments by entering requests in natural language.

The application extracts the requested technical topic, difficulty level, and number of questions using rule-based intent processing. It then filters a question dataset stored in a CSV file and displays questions that match the user's requirements.

This project uses a rule-based approach instead of an external AI API, so it can generate assessments without requiring paid OpenAI API credits.

## GitHub Repository

[https://github.com/Srujana-Allada/Intent-Based-Assessment-Orchestrator]
(https://github.com/Srujana-Allada/Intent-Based-Assessment-Orchestrator)

## Features

- **Natural-Language Input:** Users can describe the assessment they need in a simple text prompt.
- **Topic Detection:** Identifies supported technical topics from the user's request.
- **Difficulty Detection:** Extracts the requested difficulty level, such as Easy, Medium, or Hard.
- **Question Count Extraction:** Identifies the number of questions requested.
- **Dataset-Based Filtering:** Retrieves questions that match the detected topic and difficulty.
- **Assessment Display:** Presents the selected questions through an interactive Streamlit interface.
- **CSV Export:** Allows users to download the generated assessment as a CSV file.
- **No Paid API Required:** Uses rule-based processing without making external AI API calls.

## Technologies Used

- Python
- Streamlit
- Pandas
- CSV
- Git and GitHub

## Supported Topics

The application is configured to support topics including:

- Python
- Java
- JavaScript
- React
- SQL
- HTML
- CSS
- C++
- C#
- Data Structures
- Machine Learning
- Operating Systems
- Database Management Systems (DBMS)

The exact topics available depend on the topic aliases configured in `app.py`.

## Project Structure

```text
Intent-Based-Assessment-Orchestrator/
├── app.py
├── question.csv
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

**Note:** The `.venv/` virtual environment and `.streamlit/secrets.toml` file are excluded from the Git repository. The virtual environment is maintained locally, and secret credentials must not be committed.

## Installation and Setup

### Prerequisites

- Python installed on your computer
- Git installed on your computer
- A web browser

### 1. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/Srujana-Allada/Intent-Based-Assessment-Orchestrator.git
```

Navigate to the project directory:

```bash
cd Intent-Based-Assessment-Orchestrator
```

### 2. Create a Virtual Environment

On Windows, run:

```powershell
python -m venv .venv
```

### 3. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell activation is restricted, you can use the virtual environment's Python executable directly in the following steps.

### 4. Install Dependencies

```powershell
python -m pip install streamlit pandas
```

### 5. Run the Application

```powershell
python -m streamlit run app.py
```

Streamlit will display a local URL, usually:

```text
http://localhost:8501
```

Open that URL in your browser to use the application.

If you are using an existing virtual environment on Windows, you can also launch the app directly with:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## How to Use the Application

1. Start the application using the Streamlit command.
2. Open the local URL in your browser.
3. Enter a request specifying the technical topic, difficulty,