import re


class SkillExtractor:
    

    SKILL_MAP = {
        "python": "Python",
        "java": "Java",
        "c++": "C++",
        "c": "C",
        "javascript": "JavaScript",
        "typescript": "TypeScript",
        "react": "React",
        "next.js": "Next.js",
        "node.js": "Node.js",
        "express": "Express",
        "fastapi": "FastAPI",
        "flask": "Flask",
        "django": "Django",
        "spring": "Spring",
        "sql": "SQL",
        "mysql": "MySQL",
        "postgresql": "PostgreSQL",
        "mongodb": "MongoDB",
        "redis": "Redis",
        "oracle": "Oracle",
        "aws": "AWS",
        "azure": "Azure",
        "gcp": "GCP",
        "docker": "Docker",
        "kubernetes": "Kubernetes",
        "git": "Git",
        "github": "GitHub",
        "gitlab": "GitLab",
        "linux": "Linux",
        "tensorflow": "TensorFlow",
        "pytorch": "PyTorch",
        "keras": "Keras",
        "opencv": "OpenCV",
        "scikit-learn": "Scikit-learn",
        "numpy": "NumPy",
        "pandas": "Pandas",
        "langchain": "LangChain",
        "llm": "LLMs",
        "transformer": "Transformers",
        "huggingface": "Hugging Face",
        "xgboost": "XGBoost",
        "lightgbm": "LightGBM",
        "spark": "Apache Spark",
        "hadoop": "Hadoop",
        "kafka": "Kafka",
        "airflow": "Airflow",
        "tableau": "Tableau",
        "power bi": "Power BI",
        "html": "HTML",
        "css": "CSS",
        "tailwind": "Tailwind CSS",
        "bootstrap": "Bootstrap",
    }

    @staticmethod
    def extract(text: str):

        lower_text = text.lower()

        skills = []

        for keyword, skill_name in SkillExtractor.SKILL_MAP.items():

            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, lower_text):
                skills.append(
                    {
                        "name": skill_name,
                        "proficiency": "",
                        "endorsements": 0,
                        "duration_months": 0,
                    }
                )

        unique = {}

        for skill in skills:
            unique[skill["name"]] = skill

        return list(unique.values())