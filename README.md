# Student Career & Placement Readiness Analyzer

A Streamlit application that uses LangChain, Groq, and Pydantic to evaluate how a student's skills and experience align with a preferred job role. It highlights evidence-backed strengths, identifies skill gaps, and provides a learning roadmap and interview practice.

## Live Demo

[Open the Student Career & Placement Readiness Analyzer](https://student-career-analyzer.streamlit.app/)

## Application screens

| Screen | What it shows |
|---|---|
| Home | Project introduction, features, and a **Start Analysis** button |
| Student Profile | Separate fields for personal and academic details, skills, project experience, and career preferences |
| Analysis Dashboard | A two-column profile table and a career readiness report with a summary, strengths, skill gaps, recommended roles, and preparation steps |
| Learning Roadmap | Four weeks of learning goals, practice tasks, and portfolio deliverables |
| Interview Preparation | Technical questions, coding practice, project discussion, and HR interview preparation with answer checkpoints |

Career interest is the broad domain, such as Data Science. The preferred job role, such as Data Scientist, is the target used to assess readiness and generate recommendations.

## Run locally

Use Python 3.10 or later and a Groq API key. Open a terminal in the project folder.

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS or Linux**

```bash
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure Groq

Create a `.env` file next to `app.py` and set your API key.

```dotenv
GROQ_API_KEY=your_actual_groq_key
```

Keep `.env` in `.gitignore`. The model is configured in `config/settings.py` and initialized in `models/llm_config.py`.

### 4. Start Streamlit

```bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal. Choose **Start Analysis**, complete the form, and click **Analyze Profile**. A successful submission opens the Dashboard automatically.

## Project structure

```text
student-career-analyzer/
├── app.py
├── config/
│   └── settings.py
├── models/
│   └── llm_config.py
├── prompts/
│   ├── profile_prompt.py
│   ├── skill_prompt.py
│   ├── career_prompt.py
│   ├── roadmap_prompt.py
│   └── interview_prompt.py
├── parsers/
│   └── output_schemas.py
├── services/
│   ├── profile_analyzer.py
│   ├── career_analyzer.py
│   └── roadmap_generator.py
├── utils/
│   └── validators.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Analysis workflow

```mermaid
flowchart TD
    Form["Student Profile form"] --> Check["Validate required inputs"]
    Check --> Service["Run analysis service"]
    Service --> Model["Send LangChain prompts to Groq"]
    Model --> Parse["Parse structured output with Pydantic"]
    Parse --> Report["Save report in session state"]
    Report --> Dashboard["Analysis Dashboard"]
    Report --> Roadmap["Learning Roadmap"]
    Report --> Interview["Interview Preparation"]
```

The analysis distinguishes self-reported skills from skills demonstrated in projects. The language model assesses evidence levels, and Python calculates the weighted readiness score. Categories with insufficient evidence are excluded from the calculation. **Rubric coverage** shows the share of the weighted rubric that could be assessed. A score with less than 100% coverage is labeled **partial** and is intended for educational self-assessment.

## Sample profile

| Field | Example value |
|---|---|
| Student name | Ananya Rao |
| Email | Leave blank |
| Qualification | B.Tech |
| Branch | Computer Science |
| Graduation year | 2026 |
| Academic score | 8.1 |
| Score scale | CGPA (0–10) |
| Programming skills | Python, SQL |
| Technical skills | Pandas, scikit-learn, Machine Learning |
| Projects and contributions | Used SQL and Pandas for retail sales analysis. Built a churn prediction model and compared precision and recall on a held-out test set. |
| Internship experience | Leave blank |
| Certifications | Machine Learning Fundamentals |
| Career interest | Data Science |
| Preferred job role | Data Scientist |

The report should cite the projects as evidence for SQL, Pandas, and basic model evaluation. The roadmap should suggest intermediate improvements such as cross-validation or a stronger training pipeline.

## Testing checklist

| Test | Expected result |
|---|---|
| Beginner profile | Identifies foundational gaps and suggests a first portfolio project. |
| Intermediate profile | Cites the two completed projects and recommends intermediate improvements. |
| Advanced profile | Uses project and internship evidence to recommend role-specific preparation such as deployment or monitoring. |
| Incomplete profile | Accepts blank optional fields, flags missing evidence, and avoids inventing experience. |
| Invalid form values | Rejects out-of-range values or shows a clear warning for missing required fields, invalid email, or a score above the selected scale. |
| Groq API failure | Shows an error and keeps the user on the form. For HTTP 429, the app displays the wait time when Groq supplies it. |
| Parser failure | Rejects malformed output or an invalid readiness level. The UI reports the failure without a traceback. |
| Compare recommendations | Advice progresses from fundamentals to project improvements to deployment as the evidence increases. |

Record actual results and screenshots separately after running the tests.
