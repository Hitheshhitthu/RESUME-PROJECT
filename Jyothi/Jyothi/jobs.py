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


def show_jobs():

    # =========================
    # SAMPLE JOB DATA
    # =========================
    jobs = [
        {
            "title": "Python Developer",
            "company": "TechCorp",
            "location": "Hyderabad",
            "salary": "₹8 LPA",
            "skills": ["Python", "Django", "SQL", "Git"]
        },
        {
            "title": "Frontend Developer",
            "company": "WebWorks",
            "location": "Bangalore",
            "salary": "₹6 LPA",
            "skills": ["HTML", "CSS", "JavaScript", "React"]
        },
        {
            "title": "Data Analyst",
            "company": "DataVision",
            "location": "Chennai",
            "salary": "₹7 LPA",
            "skills": ["SQL", "Python", "Excel", "Tableau"]
        },
        {
            "title": "Machine Learning Engineer",
            "company": "AI Labs",
            "location": "Pune",
            "salary": "₹10 LPA",
            "skills": ["Python", "Machine Learning", "TensorFlow", "Docker"]
        },
        {
            "title": "Backend Developer",
            "company": "CloudWorks",
            "location": "Delhi",
            "salary": "₹9 LPA",
            "skills": ["Java", "Spring", "SQL", "Git"]
        }
    ]

    # Example detected skills
    skills_found = ["Python", "SQL", "React"]
    highlighted_skill = skills_found[0] if skills_found else None

    # Session
    st.session_state.setdefault("applied_jobs", [])

    st.markdown("---")
    st.subheader("💡 Job Recommendations")

    # =========================
    # FILTER JOBS
    # =========================
    highly_recommended = []
    recommended_jobs = []

    for job in jobs:

        if highlighted_skill and highlighted_skill in job["skills"]:
            highly_recommended.append(job)

        else:
            for skill in skills_found:
                if skill in job["skills"]:
                    recommended_jobs.append(job)
                    break

    # =========================
    # HIGHLY RECOMMENDED
    # =========================
    if highly_recommended:

        st.markdown("### ⭐ Highly Recommended Jobs")

        for i, job in enumerate(highly_recommended):

            st.info(f"💼 {job['title']}")
            st.write(f"🏢 Company: {job['company']}")
            st.write(f"📍 Location: {job['location']}")
            st.write(f"💰 Salary: {job['salary']}")
            st.write(
                f"🛠 Required Skills: {', '.join(job['skills'])}"
            )

            if st.button(
                f"Apply Now - {job['title']}",
                key=f"apply_high_{i}"
            ):
                st.session_state[
                    f"show_form_high_{i}"
                ] = True

            if st.session_state.get(
                f"show_form_high_{i}",
                False
            ):

                with st.form(
                    f"form_high_{i}"
                ):

                    st.subheader(
                        "📄 Job Application Form"
                    )

                    email = st.text_input(
                        "Email ID *",
                        key=f"email_high_{i}"
                    )

                    fname = st.text_input(
                        "First Name *",
                        key=f"fname_high_{i}"
                    )

                    lname = st.text_input(
                        "Last Name *",
                        key=f"lname_high_{i}"
                    )

                    phone = st.text_input(
                        "Phone Number *",
                        key=f"phone_high_{i}"
                    )

                    reason = st.text_area(
                        "Why You Choose Our Company *",
                        key=f"reason_high_{i}"
                    )

                    submit = st.form_submit_button(
                        "Submit Application"
                    )

                    if submit:

                        if email.strip() == "":
                            st.error(
                                "⚠️ Email ID is required"
                            )

                        elif fname.strip() == "":
                            st.error(
                                "⚠️ First Name is required"
                            )

                        elif lname.strip() == "":
                            st.error(
                                "⚠️ Last Name is required"
                            )

                        elif phone.strip() == "":
                            st.error(
                                "⚠️ Phone Number is required"
                            )

                        elif reason.strip() == "":
                            st.error(
                                "⚠️ Reason is required"
                            )

                        else:

                            already = any(
                                x["title"] ==
                                job["title"]

                                for x in
                                st.session_state.applied_jobs
                            )

                            if already:

                                st.warning(
                                    "You already applied for this job"
                                )

                            else:

                                st.session_state.applied_jobs.append(
                                    job
                                )

                                st.success(
                                    "✅ Application Submitted Successfully"
                                )

                                st.session_state[
                                    f"show_form_high_{i}"
                                ] = False

    # =========================
    # RECOMMENDED
    # =========================
    if recommended_jobs:

        st.markdown(
            "### 📌 Recommended Jobs"
        )

        for i, job in enumerate(
            recommended_jobs
        ):

            st.info(
                f"💼 {job['title']}"
            )

            st.write(
                f"🏢 Company: {job['company']}"
            )

            st.write(
                f"📍 Location: {job['location']}"
            )

            st.write(
                f"💰 Salary: {job['salary']}"
            )

            st.write(
                f"🛠 Required Skills: {', '.join(job['skills'])}"
            )

            if st.button(
                f"Apply Now - {job['title']}",
                key=f"apply_rec_{i}"
            ):
                st.session_state[
                    f"show_form_rec_{i}"
                ] = True

            if st.session_state.get(
                f"show_form_rec_{i}",
                False
            ):

                with st.form(
                    f"form_rec_{i}"
                ):

                    st.subheader(
                        "📄 Job Application Form"
                    )

                    email = st.text_input(
                        "Email ID *",
                        key=f"email_rec_{i}"
                    )

                    fname = st.text_input(
                        "First Name *",
                        key=f"fname_rec_{i}"
                    )

                    lname = st.text_input(
                        "Last Name *",
                        key=f"lname_rec_{i}"
                    )

                    phone = st.text_input(
                        "Phone Number *",
                        key=f"phone_rec_{i}"
                    )

                    reason = st.text_area(
                        "Why You Choose Our Company *",
                        key=f"reason_rec_{i}"
                    )

                    submit = st.form_submit_button(
                        "Submit Application"
                    )

                    if submit:

                        if email.strip() == "":
                            st.error(
                                "⚠️ Email ID is required"
                            )

                        elif fname.strip() == "":
                            st.error(
                                "⚠️ First Name is required"
                            )

                        elif lname.strip() == "":
                            st.error(
                                "⚠️ Last Name is required"
                            )

                        elif phone.strip() == "":
                            st.error(
                                "⚠️ Phone Number is required"
                            )

                        elif reason.strip() == "":
                            st.error(
                                "⚠️ Reason is required"
                            )

                        else:

                            already = any(
                                x["title"] ==
                                job["title"]

                                for x in
                                st.session_state.applied_jobs
                            )

                            if already:

                                st.warning(
                                    "You already applied for this job"
                                )

                            else:

                                st.session_state.applied_jobs.append(
                                    job
                                )

                                st.success(
                                    "✅ Application Submitted Successfully"
                                )

                                st.session_state[
                                    f"show_form_rec_{i}"
                                ] = False

    # =========================
    # APPLIED JOBS
    # =========================
    st.markdown(
        "### 📂 Applied Jobs"
    )

    if st.session_state.applied_jobs:

        for job in (
            st.session_state.applied_jobs
        ):

            st.success(
                f"✔️ {job['title']} at "
                f"{job['company']} "
                f"({job['location']})"
            )

    else:

        st.info(
            "No jobs applied yet"
        )