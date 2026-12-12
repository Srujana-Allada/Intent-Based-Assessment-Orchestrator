
import re
from pathlib import Path

import pandas as pd
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Intent-Based Assessment Orchestrator",
    page_icon="🧭",
    layout="centered",
)

st.title("🎯 Intent-Based Assessment Orchestrator")

st.markdown(
    """
    <style>
    .stButton > button {
        background-color: #27af5f !important;
        color: white !important;
        border: none !important;
    }

    .stButton > button:hover {
        background-color: #239a54 !important;
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# 2. SIDEBAR
# --------------------------------------------------

st.sidebar.header("About this app")

st.sidebar.markdown(
    """
    This application converts hiring needs into
    technical assessments.

    **Features**
    - Topic extraction
    - Difficulty detection
    - Question count detection
    - CSV question filtering
    - Assessment metrics

    **Supported topics**
    Python, Java, JavaScript, React, SQL, HTML,
    CSS, C++, C#, Data Structures, Machine Learning,
    Operating Systems and DBMS.

    **No OpenAI API key or API credits required.**

    Questions are loaded from `questions.csv`,
    or from `question.csv` if the first file is absent.
    """
)


# --------------------------------------------------
# 3. TOPIC KEYWORDS
# --------------------------------------------------

TOPICS = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "React": ["react", "reactjs", "react.js"],
    "SQL": ["sql", "mysql", "postgresql", "postgres"],
    "HTML": ["html"],
    "CSS": ["css"],
    "C++": ["c++", "cpp"],
    "C#": ["c#", "c sharp"],
    "Data Structures": ["data structures", "dsa"],
    "Machine Learning": ["machine learning", "ml"],
    "Operating Systems": ["operating systems", "os"],
    "DBMS": ["dbms", "database management"],
}


# --------------------------------------------------
# 4. RULE-BASED INTENT EXTRACTION
# --------------------------------------------------

def extract_intent(intent: str):
    """
    Extract topic, difficulty and question count
    using Python rules, without an external API.

    Returns:
        (topic, difficulty, count), or None if
        the topic cannot be identified.
    """

    text = intent.casefold()

    # Find topic. Longer aliases are checked first.
    topic = None

    aliases = []

    for topic_name, topic_aliases in TOPICS.items():
        for alias in topic_aliases:
            aliases.append((topic_name, alias))

    aliases.sort(key=lambda item: len(item[1]), reverse=True)

    for topic_name, alias in aliases:
        pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

        if re.search(pattern, text):
            topic = topic_name
            break

    # Determine difficulty.
    # Advanced and senior requests map to Hard.
    if re.search(
        r"\b(hard|difficult|advanced|senior)\b",
        text,
    ):
        difficulty = "Hard"

    elif re.search(
        r"\b(medium|moderate|intermediate|mid[- ]level)\b",
        text,
    ):
        difficulty = "Medium"

    elif re.search(
        r"\b(easy|beginner|basic|junior)\b",
        text,
    ):
        difficulty = "Easy"

    else:
        # Default when difficulty is not specified.
        difficulty = "Easy"

    # Extract the question count.
    number_words = {
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }

    number_pattern = (
        r"(\d+|one|two|three|four|five|six|seven|"
        r"eight|nine|ten)"
    )

    count = None

    # First, look for a number followed by "questions",
    # allowing intervening words such as "easy Python".
    count_match = re.search(
        number_pattern + r"(?:\s+\w+){0,4}\s+questions?\b",
        text,
    )

    # Also support prompts such as "generate 5 questions".
    if not count_match:
        count_match = re.search(
            r"\b(?:generate|create|give|need|want|"
            r"provide|select)\s+" + number_pattern,
            text,
        )

    if count_match:
        value = count_match.group(1)

        if value.isdigit():
            count = int(value)
        else:
            count = number_words[value]

    # Use a default of 5 questions if not specified.
    if count is None:
        count = 5

    # Prevent invalid or excessively large requests.
    if count < 1 or count > 100:
        return None

    # Topic is required for filtering.
    if topic is None:
        return None

    return topic, difficulty, count


# --------------------------------------------------
# 5. LOAD THE QUESTION DATASET
# --------------------------------------------------

def load_questions_df():
    """Load the first available supported CSV file."""

    project_folder = Path(__file__).parent

    candidates = [
        project_folder / "questions.csv",
        project_folder / "question.csv",
    ]

    csv_path = next(
        (path for path in candidates if path.exists()),
        None,
    )

    if csv_path is None:
        return None, None

    try:
        df = pd.read_csv(csv_path)

        # Normalize column names without changing data.
        df.columns = [
            str(column).strip().lower()
            for column in df.columns
        ]

        return df, csv_path

    except Exception as error:
        st.error(f"Could not read the CSV file: {error}")
        return None, csv_path


# --------------------------------------------------
# 6. FILTER QUESTIONS
# --------------------------------------------------

def filter_by_intent(
    df: pd.DataFrame,
    topic: str,
    difficulty: str,
    count: int,
) -> pd.DataFrame:
    """Filter by topic and difficulty, then limit count."""

    topic_col = "topic" if "topic" in df.columns else None
    difficulty_col = (
        "difficulty" if "difficulty" in df.columns else None
    )

    if topic_col is None:
        st.error(
            "The CSV file needs a 'topic' column. "
            "Please check the dataset column names."
        )
        return df.iloc[0:0]

    if difficulty_col is None:
        st.error(
            "The CSV file needs a 'difficulty' column. "
            "Please check the dataset column names."
        )
        return df.iloc[0:0]

    # Match topic and difficulty without case sensitivity
    # and ignore accidental spaces in CSV values.
    topic_values = (
        df[topic_col].astype(str).str.strip().str.casefold()
    )

    difficulty_values = (
        df[difficulty_col].astype(str).str.strip().str.casefold()
    )

    filtered = df[
        (topic_values == topic.casefold())
        & (difficulty_values == difficulty.casefold())
    ]

    return filtered.head(count)


# --------------------------------------------------
# 7. USER INPUT
# --------------------------------------------------

user_need = st.text_input(
    "Describe your hiring needs",
    placeholder=(
        "Example: Hire a Python developer "
        "and generate 5 easy questions"
    ),
)

st.caption(
    "Mention a supported topic, difficulty and "
    "number of questions for the best results."
)

st.divider()


# --------------------------------------------------
# 8. GENERATE ASSESSMENT
# --------------------------------------------------

if st.button("Generate", use_container_width=True):

    if not user_need.strip():
        st.warning("Please describe your hiring needs.")
        st.stop()

    # Load dataset.
    df, csv_path = load_questions_df()

    if csv_path is None:
        st.error(
            "Question CSV not found. Place questions.csv "
            "or question.csv in the same folder as app.py."
        )
        st.stop()

    if df is None or df.empty:
        st.error("The question CSV is empty or could not be loaded.")
        st.stop()

    st.caption(f"Using dataset: {csv_path.name}")

    # Extract intent without OpenAI.
    extracted = extract_intent(user_need)

    if extracted is None:
        st.warning(
            "Could not identify a supported topic, or the "
            "question count is invalid. Try a prompt such as "
            "'I want 5 easy Python questions'."
        )
        st.stop()

    topic, difficulty, count = extracted

    # Display extracted intent.
    st.subheader("Extracted Intent")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Topic", topic)

    with col2:
        st.metric("Difficulty", difficulty)

    with col3:
        st.metric("Requested Questions", count)

    # Filter dataset.
    show_df = filter_by_intent(
        df,
        topic,
        difficulty,
        count,
    )

    st.subheader("Assessment Questions")

    if show_df.empty:
        st.warning(
            f"No matching {difficulty} questions were found "
            f"for {topic} in {csv_path.name}. "
            "Check the topic and difficulty values in your CSV."
        )
        st.stop()

    # Calculate assessment metrics.
    total_questions = len(show_df)

    difficulty_mapping = {
        "easy": 1,
        "medium": 2,
        "hard": 3,
    }

    reverse_mapping = {
        1: "Easy",
        2: "Medium",
        3: "Hard",
    }

    difficulty_scores = (
        show_df["difficulty"]
        .astype(str)
        .str.strip()
        .str.casefold()
        .map(difficulty_mapping)
    )

    if difficulty_scores.notna().any():
        average_score = difficulty_scores.dropna().mean()
        nearest_score = int(round(average_score))

        average_difficulty = reverse_mapping.get(
            nearest_score,
            "N/A",
        )
    else:
        average_difficulty = "N/A"

    time_mapping = {
        "easy": 2,
        "medium": 4,
        "hard": 6,
    }

    total_minutes = (
        show_df["difficulty"]
        .astype(str)
        .str.strip()
        .str.casefold()
        .map(time_mapping)
        .fillna(3)
        .sum()
    )

    # Show metrics.
    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("Total Questions", total_questions)

    with metric2:
        st.metric("Average Difficulty", average_difficulty)

    with metric3:
        st.metric(
            "Estimated Time",
            f"{int(total_minutes)} min",
        )

    st.success(
        f"Assessment generated successfully: "
        f"{total_questions} question(s)."
    )

    # Display question text when available.
    if "question" in show_df.columns:
        st.dataframe(
            show_df[["question"]],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.dataframe(
            show_df,
            use_container_width=True,
            hide_index=True,
        )

    # Allow the user to download the generated assessment.
    csv_output = show_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Assessment CSV",
        data=csv_output,
        file_name="generated_assessment.csv",
        mime="text/csv",
        use_container_width=True,
    )
