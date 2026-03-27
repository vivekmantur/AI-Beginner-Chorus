# 🧠 AI Resume Screening & Hiring Recommendation System

**Automated, Fair, and Explainable Hiring Decisions using Multi-Agent AI (CrewAI + Groq)**

---

## 📋 Overview

The **AI Resume Screening & Hiring Recommendation System** is a production-style, multi-agent AI application that analyzes resumes against job descriptions and generates a **fair, explainable hiring decision**.

Built using **CrewAI orchestration** and **Groq LLM inference**, the system mirrors a **real enterprise hiring workflow** by separating responsibilities across specialized AI agents such as parsing, skill matching, experience evaluation, compliance auditing, and final hiring recommendation.

This project demonstrates:

* **Agentic AI architecture**
* **Responsible & explainable AI**
* **Enterprise-style modular backend design**
* **Real-world hiring automation workflow**

---

## 🚀 Key Features

* 🤖 **Multi-Agent AI Pipeline** using CrewAI
* 📄 **Resume Parsing & Structured Extraction**
* 🧩 **Skill Matching vs Job Description**
* 📊 **Experience Relevance Scoring**
* 🛡️ **Bias & Compliance Validation for Fair Hiring**
* ✅ **Final Hire/Reject Recommendation with Confidence**
* ⚡ **Fast Inference via Groq LLM**
* 🏗️ **Clean, Modular, Production-Style Architecture**

---

## 🏗️ Architecture

### AI Hiring Flow

```
Resume + Job Description
        ↓
Resume Parser Agent
        ↓
Skill Matcher Agent
        ↓
Experience Evaluator Agent
        ↓
Bias & Compliance Agent
        ↓
Hiring Recommendation Agent
        ↓
Final Hiring Decision
```

Each agent has a **single responsibility**, reflecting a **real enterprise hiring review pipeline**.

---

## 🧠 Technology Stack

**AI & Backend**

* Python 3.11
* CrewAI (multi-agent orchestration)
* LiteLLM (LLM provider abstraction)
* Groq LLM (fast inference)
* python-dotenv (environment management)

**Architecture**

* Modular agent/task separation
* Factory-based crew orchestration
* Sequential AI decision pipeline

---

## 📁 Project Structure

```
ai_hiring_using_crew/
│
├── agents/                         # AI agent definitions
│   ├── resume_parser_agent.py
│   ├── skill_matcher_agent.py
│   ├── experience_evaluator_agent.py
│   ├── bias_compliance_agent.py
│   └── hiring_recommendation_agent.py
│
├── tasks/                          # Task logic (1 per agent)
│   ├── parse_resume_task.py
│   ├── match_skills_task.py
│   ├── evaluate_experience_task.py
│   ├── bias_check_task.py
│   └── hiring_decision_task.py
│
├── crew.py                         # Crew orchestration layer
├── main.py                         # Application entry point
├── .env                            # Environment variables (ignored)
├── requirements.txt                # Python dependencies
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-url>
cd ai_hiring_using_crew
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# OR
source venv/bin/activate     # macOS/Linux
```

---

### 3️⃣ Install Dependencies

```bash
pip install crewai litellm python-dotenv
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ Never commit `.env` to version control.

---

### 5️⃣ Run the Application

```bash
python main.py
```

You will see:

* Sequential agent execution
* Resume analysis
* Fairness validation
* Final **AI hiring recommendation**

---

## 🧩 Agents & Responsibilities

| Agent                 | Responsibility                        |
| --------------------- | ------------------------------------- |
| Resume Parser         | Extract structured candidate details  |
| Skill Matcher         | Compare skills with job requirements  |
| Experience Evaluator  | Assess relevance & seniority          |
| Bias & Compliance     | Ensure fair, unbiased evaluation      |
| Hiring Recommendation | Produce final decision with reasoning |

---

## 🛡️ Responsible AI & Compliance

The **Bias & Compliance Agent** ensures:

* No discrimination by **age, gender, or background**
* Decisions based only on **skills and experience**
* **Explainable and legally safe** hiring outcomes

This mirrors **real enterprise AI governance practices** used in production hiring systems.

---

## 🏢 Real-World Relevance

This project represents how organizations build:

* AI hiring assistants
* Decision-support pipelines
* Multi-agent orchestration systems
* Ethical & explainable AI workflows

---

## 🔮 Future Enhancements

* 📄 **PDF resume upload & parsing**
* 🌐 **FastAPI REST API for HR integration**
* 🐳 **Docker containerization**
* 🧠 **Memory & audit logging**
* 📊 **HR analytics dashboard**
* 🔐 **Authentication & role-based access**

---

## 🔒 Security Best Practices

* Store API keys in **environment variables only**
* Never commit `.env` to Git
* Add **rate limiting & authentication** in production
* Maintain **audit logs for AI decisions**
* Regularly update dependencies

---

## 🚢 Production Deployment (Planned)

* Docker containerization
* FastAPI service exposure
* Cloud deployment on:

  * Azure Container Apps / AKS
  * AWS ECS / EKS / Fargate
  * GCP Cloud Run / GKE

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push and open a Pull Request

---

## 📝 License

MIT License.

---

## 👨‍💻 Author

**Vivek Vardhan Reddy**
Associate Software Engineer | .NET | AI Systems | Data Engineering

---

## ⭐ Support

If this project helped you:

* ⭐ Star the repository
* 🍴 Fork and extend
* 🧠 Build your own agentic AI system

---

**Built with ❤️ using CrewAI, Groq, and Responsible AI principles**
