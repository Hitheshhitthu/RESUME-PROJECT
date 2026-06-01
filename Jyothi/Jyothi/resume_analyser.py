import streamlit as st


def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
        st.set_page_config(
    page_title="Placement Assistance Portal",
    layout="wide"
)

load_css()
import streamlit as st
import PyPDF2
import docx
import re


def show_resume():

    # ---------------- SESSION STATE ----------------
    if "resume_uploaded" not in st.session_state:
        st.session_state.resume_uploaded = False

    if "detected_skills" not in st.session_state:
        st.session_state.detected_skills = []

    if "resume_level" not in st.session_state:
        st.session_state.resume_level = "basic"

    if "test_completed" not in st.session_state:
        st.session_state.test_completed = False

    if "test_score" not in st.session_state:
        st.session_state.test_score = 0


    # ---------------- TEXT EXTRACTION ----------------
    def extract_pdf(file):
        text = ""

        try:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text

        except:
            return ""

        return text


    def extract_docx(file):
        text = ""

        try:
            doc = docx.Document(file)

            for para in doc.paragraphs:
                text += para.text + " "

        except:
            return ""

        return text


    def clean_text(text):
        return re.sub(r'\s+', ' ', text.lower())


    # ---------------- SKILL DATABASE ----------------
    SKILL_KEYWORDS = {
        "Python": "Python is valuable for AI, Data Science, Automation, and Backend Development.",
        "Java": "Java is widely used in enterprise applications and backend systems.",
        "SQL": "SQL is essential for database management and backend roles.",
        "HTML": "HTML forms the structure of websites and web applications.",
        "CSS": "CSS improves website styling and responsive design.",
        "JavaScript": "JavaScript enables dynamic and interactive web applications.",
        "React": "React is one of the most demanded frontend frameworks.",
        "Node": "Node.js is useful for scalable backend applications.",
        "Django": "Django helps build secure and powerful Python web apps.",
        "Flask": "Flask is lightweight and useful for APIs and mini projects.",
        "Machine Learning": "Machine Learning skills are highly demanded in AI industries.",
        "Angular": "Angular is used in enterprise frontend development.",
        "Spring": "Spring Framework is important for Java backend systems.",
        "MongoDB": "MongoDB is a popular NoSQL database technology.",
        "MySQL": "MySQL is one of the most widely used databases.",
        "API": "API integration skills are important for modern applications.",
        "C++": "C++ is useful for system programming and DSA.",
        "C#": "C# is commonly used in .NET application development.",
        "Git": "Git is essential for version control and teamwork.",
        "Docker": "Docker helps in deployment and containerization."
    }


    PROJECT_KEYWORDS = [
        "project", "internship", "developed", "built", "implemented",
        "designed", "worked", "experience", "team", "deployment"
    ]


    # ---------------- EXPERIENCE DETECTION ----------------
    def detect_experience_level(text):
        text = text.lower()

        fresher_keywords = [
            "fresher","student","internship","intern","college",
            "university","b.tech","btech","graduate",
            "academic project","final year project"
        ]

        experienced_keywords = [
            "years of experience","professional experience",
            "senior developer","team lead","software engineer",
            "full stack developer","worked at","company",
            "client","production environment","deployment",
            "leadership"
        ]

        fresher_score = sum(
            2 for word in fresher_keywords if word in text
        )

        experienced_score = sum(
            3 for word in experienced_keywords if word in text
        )

        year_patterns = [
            r'(\d+)\+?\s+years',
            r'(\d+)\+?\s+year',
            r'(\d+)\s+yrs'
        ]

        for pattern in year_patterns:
            matches = re.findall(pattern, text)

            for match in matches:
                years = int(match)

                if years >= 2:
                    experienced_score += 5

        return (
            "Experienced"
            if experienced_score > fresher_score
            else "Fresher"
        )


    # ---------------- ATS SCORE ----------------
    def calculate_ats_score(text):

        score = 0

        layout_keywords = [
            "email","phone","education","skills",
            "experience","projects","linkedin","github"
        ]

        layout_score = sum(
            4 for k in layout_keywords if k in text
        )

        score += min(layout_score, 30)

        skill_score = sum(
            3 for skill in SKILL_KEYWORDS
            if skill.lower() in text
        )

        score += min(skill_score, 40)

        project_score = sum(
            4 for word in PROJECT_KEYWORDS
            if word in text
        )

        score += min(project_score, 30)

        return min(score, 100)


    # ---------------- DETECT SKILLS ----------------
    def detect_skills(text):
        return [
            skill for skill in SKILL_KEYWORDS
            if skill.lower() in text
        ]


    def detect_keywords(text):
        return [
            word for word in PROJECT_KEYWORDS
            if word in text
        ]


    # ---------------- UI ----------------
    st.title("📄 Smart Resume Analyzer")
    st.subheader("Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF / DOCX)",
        type=["pdf", "docx"]
    )

    resume_text = ""

    if uploaded_file is not None:

        file_type = uploaded_file.name.split(".")[-1]

        if file_type == "pdf":
            resume_text = extract_pdf(uploaded_file)
        else:
            resume_text = extract_docx(uploaded_file)

        if resume_text:

            cleaned = clean_text(resume_text)

            score = calculate_ats_score(cleaned)

            skills_found = detect_skills(cleaned)

            keywords_found = detect_keywords(cleaned)

            experience_level = detect_experience_level(cleaned)

            st.session_state.detected_skills = skills_found

            st.session_state.resume_level = (
                "advanced"
                if experience_level == "Experienced"
                else "basic"
            )

            st.session_state.resume_uploaded = True

            st.markdown("---")
            st.subheader("Resume Score")
            st.metric("Score", f"{score}/100")

            if experience_level == "Experienced":
                st.success("Experienced Resume Detected")
                st.write(
                    "This resume contains professional experience, industry-level keywords, and work achievements."
                )
            else:
                st.info("Fresher Resume Detected")
                st.write(
                    "This resume mainly focuses on education, internships, projects, and entry-level skills."
                )

            if score < 40:
                st.error("Weak Resume")
            elif score < 70:
                st.warning("Average Resume")
            else:
                st.success("Strong Resume")

            st.markdown("### Detected Skills")

            if skills_found:

                cols = st.columns(
                    min(len(skills_found), 5)
                )

                for i, skill in enumerate(skills_found):

                    with cols[i % 5]:
                        st.success(skill)

                highlighted_skill = skills_found[0]

                st.markdown("---")

                st.subheader(
                    f"Highlighted Skill: {highlighted_skill}"
                )

                st.info(
                    SKILL_KEYWORDS[
                        highlighted_skill
                    ]
                )

            else:
                st.warning(
                    "No major skills detected"
                )


            st.markdown(
                "### Detected Keywords"
            )

            if keywords_found:

                cols2 = st.columns(
                    min(len(keywords_found), 5)
                )

                for i, word in enumerate(
                    keywords_found
                ):

                    with cols2[i % 5]:
                        st.info(word)

            else:
                st.warning(
                    "No important keywords detected"
                )


            st.markdown(
                "### Suggestions"
            )

            if "python" not in cleaned:
                st.info(
                    "Add Python skill to improve technical strength."
                )

            if "sql" not in cleaned:
                st.info(
                    "Add SQL skill for database/backend opportunities."
                )

            if "project" not in cleaned:
                st.info(
                    "Add project details to improve ATS score."
                )

            if "github" not in cleaned:
                st.info(
                    "Add GitHub profile for better portfolio visibility."
                )

            if "linkedin" not in cleaned:
                st.info(
                    "Add LinkedIn profile for professional networking."
                )

            st.markdown("---")

            # fixed line
            if st.button("📝 Ready To Take Test"):
                st.session_state.page = "Mock Test"
                st.rerun()

        else:
            st.error(
                "Could not extract text from resume"
            )


    # ---------------- MANUAL FORM ----------------
    st.markdown("---")

    with st.expander(
        "Don't have a resume? Fill the form manually"
    ):

        with st.form(
            "manual_form"
        ):

            st.subheader(
                "Manual Resume Form"
            )

            col1, col2 = st.columns(2)

            with col1:

                name = st.text_input(
                    "Full Name *"
                )

                email = st.text_input(
                    "Email *"
                )

                phone = st.text_input(
                    "Phone Number *"
                )

                education = st.text_input(
                    "Education *"
                )

            with col2:

                skills = st.text_area(
                    "Skills *"
                )

                projects = st.text_area(
                    "Projects *"
                )

                experience = st.text_input(
                    "Experience"
                )

                linkedin = st.text_input(
                    "LinkedIn"
                )

            submitted = st.form_submit_button(
                "Submit"
            )

            if submitted:

                if not all([
                    name.strip(),
                    email.strip(),
                    phone.strip(),
                    education.strip(),
                    skills.strip(),
                    projects.strip()
                ]):

                    st.error(
                        "⚠️ Please fill all required fields before submitting."
                    )

                else:

                    st.success(
                        "Resume details submitted successfully!"
                    )