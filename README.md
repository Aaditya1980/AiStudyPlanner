# 📚 AI Study Planner

A smart, interactive web application built with Python and Streamlit to help students plan their exam preparation efficiently. It automatically distributes study hours across subjects based on their relative difficulty levels and provides a visual dashboard to track study progress.

## 🚀 Features

- **Custom Settings**: Adjust days until the exam and available study hours per day.
- **Subject Difficulty Profiler**: Add subjects and categorize their difficulty as **Hard**, **Medium**, or **Easy**.
- **Smart Study Schedule Generator**: Automatically distributes study hours using a difficulty-weighted algorithm.
- **Progress Tracker**: Interactive checkboxes for daily study tasks to record completed subjects.
- **Visual Analytics**: Interactive plotly pie chart and progress bars visualizing study completion status.

## 📁 Repository Structure

- [main.py](file:///c:/Users/Administrator/PycharmProjects/Pythonsmartstydyplanner/main.py) - The main Python Streamlit application script.
- [requirements.txt](file:///c:/Users/Administrator/PycharmProjects/Pythonsmartstydyplanner/requirements.txt) - The Python packages needed to run this application.
- [.gitignore](file:///c:/Users/Administrator/PycharmProjects/Pythonsmartstydyplanner/.gitignore) - Speficies intentionally untracked files that Git should ignore (e.g., virtual environment folders, IDE files).

## 🛠️ Installation & Execution

Follow these steps to run the application locally:

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd Pythonsmartstydyplanner
```

### 2. Set Up a Virtual Environment (Optional but Recommended)
On Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```
On macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application
```bash
streamlit run main.py
```

Open `http://localhost:8501` in your browser to start planning!

---
*Created with Python, Streamlit, Pandas, and Plotly.*
