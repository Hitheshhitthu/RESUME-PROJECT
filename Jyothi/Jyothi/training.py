# # import streamlit as st
# # import random


# # # ====================================
# # # SESSION
# # # ====================================
# # if "easy_done" not in st.session_state:
# #     st.session_state.easy_done = False

# # if "medium_done" not in st.session_state:
# #     st.session_state.medium_done = False


# # # ====================================
# # # QUESTION GENERATOR
# # # ====================================
# # def create_questions(prefix):

# #     questions = []

# #     for i in range(1, 16):

# #         questions.append({
# #             "question": f"{prefix} Question {i}",
# #             "options": ["A", "B", "C", "D"],
# #             "answer": "A"
# #         })

# #     return questions


# # aptitude_questions = create_questions("Aptitude")
# # reasoning_questions = create_questions("Reasoning")
# # communication_questions = create_questions("Communication")
# # easy_questions = create_questions("Easy Coding")
# # medium_questions = create_questions("Medium Coding")
# # hard_questions = create_questions("Hard Coding")


# # technical_questions = [
# #     f"Technical Question {i}" for i in range(1, 16)
# # ]

# # hr_questions = [
# #     f"HR Interview Question {i}" for i in range(1, 16)
# # ]


# # # ====================================
# # # QUIZ FUNCTION
# # # ====================================
# # def show_quiz(title, questions):

# #     st.subheader(title)

# #     answers = []

# #     score = 0

# #     for i, q in enumerate(questions):

# #         st.write(f"Q{i+1}. {q['question']}")

# #         ans = st.radio(
# #             "Choose Answer",
# #             q["options"],
# #             index=None,
# #             key=f"{title}_{i}"
# #         )

# #         answers.append(ans)

# #         if ans == q["answer"]:
# #             score += 1

# #         st.markdown("---")

# #     if st.button(f"Submit {title}"):

# #         if None in answers:

# #             st.error(
# #                 "Please answer all the questions before submitting."
# #             )

# #             return False

# #         st.success(
# #             f"Score : {score}/{len(questions)}"
# #         )

# #         return True

# #     return False


# # # ====================================
# # # MAIN
# # # ====================================
# # def main():

# #     st.title("📚 Training & Assessment Portal")

# #     section = st.selectbox(
# #         "Choose Section",
# #         [
# #             "Select",
# #             "Preparation Categories",
# #             "Technical & HR Assessment"
# #         ]
# #     )

# #     # ====================================
# #     # PREPARATION
# #     # ====================================
# #     if section == "Preparation Categories":

# #         category = st.selectbox(
# #             "Choose Category",
# #             [
# #                 "Select",
# #                 "Aptitude",
# #                 "Reasoning",
# #                 "Communication",
# #                 "Coding Challenge"
# #             ]
# #         )

# #         if category == "Aptitude":

# #             show_quiz(
# #                 "Aptitude Test",
# #                 random.sample(
# #                     aptitude_questions,
# #                     len(aptitude_questions)
# #                 )
# #             )

# #         elif category == "Reasoning":

# #             show_quiz(
# #                 "Reasoning Test",
# #                 random.sample(
# #                     reasoning_questions,
# #                     len(reasoning_questions)
# #                 )
# #             )

# #         elif category == "Communication":

# #             show_quiz(
# #                 "Communication Test",
# #                 random.sample(
# #                     communication_questions,
# #                     len(communication_questions)
# #                 )
# #             )

# #         elif category == "Coding Challenge":

# #             level = st.selectbox(
# #                 "Choose Level",
# #                 [
# #                     "Easy",
# #                     "Medium",
# #                     "Hard"
# #                 ]
# #             )

# #             # EASY
# #             if level == "Easy":

# #                 done = show_quiz(
# #                     "Easy Level",
# #                     easy_questions
# #                 )

# #                 if done:
# #                     st.session_state.easy_done = True

# #             # MEDIUM
# #             elif level == "Medium":

# #                 if not st.session_state.easy_done:

# #                     st.warning(
# #                         "Complete Easy Level First"
# #                     )

# #                     return

# #                 done = show_quiz(
# #                     "Medium Level",
# #                     medium_questions
# #                 )

# #                 if done:
# #                     st.session_state.medium_done = True

# #             # HARD
# #             elif level == "Hard":

# #                 if not st.session_state.medium_done:

# #                     st.warning(
# #                         "Complete Medium Level First"
# #                     )

# #                     return

# #                 show_quiz(
# #                     "Hard Level",
# #                     hard_questions
# #                 )

# #     # ====================================
# #     # TECHNICAL + HR
# #     # ====================================
# #     elif section == "Technical & HR Assessment":

# #         module = st.selectbox(
# #             "Choose Module",
# #             [
# #                 "Select",
# #                 "Resume Building",
# #                 "Technical Interview",
# #                 "HR Interview"
# #             ]
# #         )

# #         # ====================
# #         # RESUME
# #         # ====================
# #         if module == "Resume Building":

# #             st.info("""
# # 1. Add Name + Contact Details

# # 2. Write Professional Summary

# # 3. Mention Technical Skills

# # 4. Add Academic Details

# # 5. Include Projects

# # 6. Add Internship Experience

# # 7. Mention Certifications

# # 8. Add Achievements

# # 9. Include Strengths

# # 10. Keep Resume One Page

# # 11. Use ATS Friendly Format

# # 12. Use Action Words

# # 13. Avoid Grammar Mistakes

# # 14. Export in PDF Format

# # 15. Review Before Applying
# #             """)

# #         # ====================
# #         # TECHNICAL
# #         # ====================
# #         elif module == "Technical Interview":

# #             st.subheader(
# #                 "Technical Interview Questions"
# #             )

# #             for i, q in enumerate(
# #                 technical_questions
# #             ):

# #                 st.write(
# #                     f"{i+1}. {q}"
# #                 )

# #         # ====================
# #         # HR
# #         # ====================
# #         elif module == "HR Interview":

# #             st.subheader(
# #                 "HR Interview Questions"
# #             )

# #             for i, q in enumerate(
# #                 hr_questions
# #             ):

# #                 st.write(
# #                     f"{i+1}. {q}"
# #                 )
# import streamlit as st


# def load_css():
#     with open("style.css") as f:
#         st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
#         st.set_page_config(
#     page_title="Placement Assistance Portal",
#     layout="wide"
# )

# load_css()
# import streamlit as st
# import subprocess
# import tempfile
# import os


# # ====================================
# # SESSION
# # ====================================
# if "easy_done" not in st.session_state:
#     st.session_state.easy_done = False

# if "medium_done" not in st.session_state:
#     st.session_state.medium_done = False


# # ====================================
# # QUESTIONS
# # ====================================
# aptitude_questions = [
#     {
#         "question": "A train 120 meters long passes a pole in 6 seconds. Find speed?",
#         "options": ["72 km/hr", "60 km/hr", "80 km/hr", "90 km/hr"],
#         "answer": "72 km/hr"
#     },

#     {
#         "question": "Simple interest on Rs.5000 at 10% for 2 years?",
#         "options": ["1000", "1200", "1500", "800"],
#         "answer": "1000"
#     },

#     {
#         "question": "25% of 800?",
#         "options": ["100", "200", "300", "400"],
#         "answer": "200"
#     },

#     {
#         "question": "Average of 10,20,30,40,50?",
#         "options": ["20", "30", "40", "50"],
#         "answer": "30"
#     },

#     {
#         "question": "Compound interest on 1000 for 2 years at 10%?",
#         "options": ["210", "220", "200", "250"],
#         "answer": "210"
#     }

# ] * 3


# reasoning_questions = [

#     {
#         "question": "Find next: 2,6,12,20,30,?",
#         "options": ["40", "42", "44", "46"],
#         "answer": "42"
#     },

#     {
#         "question": "If CAT = DBU then DOG = ?",
#         "options": ["EPH", "EOH", "FPH", "DPH"],
#         "answer": "EPH"
#     },

#     {
#         "question": "Clock shows 3:15. Angle between hands?",
#         "options": ["0", "7.5", "15", "30"],
#         "answer": "7.5"
#     },

#     {
#         "question": "Odd one out?",
#         "options": ["Square", "Circle", "Triangle", "Lion"],
#         "answer": "Lion"
#     },

#     {
#         "question": "A is brother of B. B is sister of C. Relation?",
#         "options": ["Brother", "Sister", "Father", "Mother"],
#         "answer": "Brother"
#     }

# ] * 3


# communication_questions = [

#     {
#         "question": "Choose correct sentence",
#         "options": [
#             "He go to school",
#             "He goes to school",
#             "He going school",
#             "He gone school"
#         ],
#         "answer": "He goes to school"
#     },

#     {
#         "question": "Synonym of Abundant?",
#         "options": ["Scarce", "Plenty", "Weak", "Tiny"],
#         "answer": "Plenty"
#     },

#     {
#         "question": "Antonym of Brave?",
#         "options": ["Coward", "Hero", "Strong", "Leader"],
#         "answer": "Coward"
#     },

#     {
#         "question": "Choose correct article",
#         "options": ["a apple", "an apple", "the apple", "no article"],
#         "answer": "an apple"
#     },

#     {
#         "question": "Past tense of Begin?",
#         "options": ["Begun", "Began", "Begin", "Begins"],
#         "answer": "Began"
#     }

# ] * 3


# technical_questions = [
#     f"Technical Interview Question {i}"
#     for i in range(1, 16)
# ]


# hr_questions = [
#     f"HR Interview Question {i}"
#     for i in range(1, 16)
# ]


# # ====================================
# # QUIZ
# # ====================================
# def show_quiz(title, questions):

#     st.subheader(title)

#     answers = []

#     score = 0

#     for i, q in enumerate(questions):

#         st.write(f"Q{i+1}. {q['question']}")

#         ans = st.radio(
#             "Choose Answer",
#             q["options"],
#             index=None,
#             key=f"{title}_{i}"
#         )

#         answers.append(ans)

#         if ans == q["answer"]:
#             score += 1

#         st.markdown("---")

#     if st.button(f"Submit {title}"):

#         if None in answers:

#             st.error(
#                 "Please answer all the questions before submitting."
#             )

#             return False

#         st.success(
#             f"Score : {score}/{len(questions)}"
#         )

#         return True

#     return False


# # ====================================
# # CODE EXECUTION
# # ====================================
# def run_python_code(code):

#     try:

#         with tempfile.NamedTemporaryFile(
#             delete=False,
#             suffix=".py",
#             mode="w"
#         ) as f:

#             f.write(code)

#             filename = f.name

#         result = subprocess.run(
#             ["python", filename],
#             capture_output=True,
#             text=True,
#             timeout=5
#         )

#         os.remove(filename)

#         if result.stderr:
#             return False, result.stderr.strip()

#         return True, result.stdout.strip()

#     except Exception as e:
#         return False, str(e)


# # ====================================
# # CODING
# # ====================================
# def coding_problem(level):

#     problems = {

#         "Easy": {

#             "title": "Two Sum",

#             "statement":
#             """
# Given nums = [2,7,11,15]
# target = 9

# Expected Output:
# [0, 1]
#             """,

#             "expected": "[0, 1]"
#         },


#         "Medium": {

#             "title": "Palindrome",

#             "statement":
#             """
# Input = madam

# Expected Output:
# True
#             """,

#             "expected": "True"
#         },


#         "Hard": {

#             "title": "Longest Substring",

#             "statement":
#             """
# Input = abcabcbb

# Expected Output:
# 3
#             """,

#             "expected": "3"
#         }
#     }


#     p = problems[level]

#     st.subheader(
#         f"{level} : {p['title']}"
#     )

#     st.code(
#         p["statement"]
#     )

#     language = st.selectbox(

#         "Choose Language",

#         [
#             "Python",
#             "Java",
#             "C",
#             "C++",
#             "JavaScript",
#             "Go",
#             "PHP"
#         ],

#         key=f"lang_{level}"
#     )

#     code = st.text_area(

#         "Write Your Code",

#         height=300,

#         key=f"code_{level}"
#     )


#     if st.button(
#         f"Run {level}",
#         key=f"run_{level}"
#     ):

#         if code.strip() == "":

#             st.error(
#                 "Code cannot be empty"
#             )

#             return


#         if language != "Python":

#             st.warning(
#                 "Currently Python execution enabled."
#             )

#             return


#         success, output = run_python_code(
#             code
#         )


#         if not success:

#             st.error(
#                 f"Compilation Error:\n{output}"
#             )

#             return


#         st.write(
#             f"Your Output : {output}"
#         )


#         if output == p["expected"]:

#             st.success(
#                 "✅ Test Cases Passed"
#             )

#             st.session_state[
#                 f"{level}_pass"
#             ] = True

#         else:

#             st.error(
#                 "❌ Test Cases Failed"
#             )


#     if st.button(
#         f"Submit {level}",
#         key=f"submit_{level}"
#     ):

#         if not st.session_state.get(
#             f"{level}_pass",
#             False
#         ):

#             st.error(
#                 "Pass testcases first."
#             )

#             return


#         st.success(
#             "Solution Submitted"
#         )

#         if level == "Easy":
#             st.session_state.easy_done = True

#         if level == "Medium":
#             st.session_state.medium_done = True


# # ====================================
# # MAIN
# # ====================================
# def main():

#     st.title(
#         "📚 Training & Assessment Portal"
#     )

#     section = st.selectbox(

#         "Choose Section",

#         [
#             "Select",
#             "Preparation Categories",
#             "Technical & HR Assessment"
#         ]
#     )


#     # ====================================
#     # PREPARATION
#     # ====================================
#     if section == "Preparation Categories":

#         category = st.selectbox(

#             "Choose Category",

#             [
#                 "Select",
#                 "Aptitude",
#                 "Reasoning",
#                 "Communication",
#                 "Coding Challenge"
#             ]
#         )


#         if category == "Aptitude":

#             show_quiz(
#                 "Aptitude Test",
#                 aptitude_questions
#             )


#         elif category == "Reasoning":

#             show_quiz(
#                 "Reasoning Test",
#                 reasoning_questions
#             )


#         elif category == "Communication":

#             show_quiz(
#                 "Communication Test",
#                 communication_questions
#             )


#         elif category == "Coding Challenge":

#             c1, c2, c3 = st.columns(3)

#             with c1:

#                 if st.button("Easy"):
#                     st.session_state.level = "Easy"


#             with c2:

#                 if st.button("Medium"):

#                     if not st.session_state.easy_done:

#                         st.error(
#                             "First solve Easy challenge."
#                         )

#                     else:

#                         st.session_state.level = "Medium"


#             with c3:

#                 if st.button("Hard"):

#                     if not st.session_state.medium_done:

#                         st.error(
#                             "First solve Medium challenge."
#                         )

#                     else:

#                         st.session_state.level = "Hard"


#             if "level" in st.session_state:

#                 coding_problem(
#                     st.session_state.level
#                 )


#     # ====================================
#     # TECHNICAL + HR
#     # ====================================
#     elif section == "Technical & HR Assessment":

#         module = st.selectbox(

#             "Choose Module",

#             [
#                 "Select",
#                 "Resume Building",
#                 "Technical Interview",
#                 "HR Interview"
#             ]
#         )


#         if module == "Resume Building":

#             st.info("""

# 1. Add Name + Contact

# 2. Professional Summary

# 3. Technical Skills

# 4. Education

# 5. Projects

# 6. Internship

# 7. Certifications

# 8. Achievements

# 9. Strengths

# 10. ATS Format

# 11. Action Words

# 12. Grammar Check

# 13. One Page

# 14. PDF Format

# 15. Review
#             """)


#         elif module == "Technical Interview":

#             for i, q in enumerate(
#                 technical_questions
#             ):

#                 st.write(
#                     f"{i+1}. {q}"
#                 )


#         elif module == "HR Interview":

#             for i, q in enumerate(
#                 hr_questions
#             ):

#                 st.write(
#                     f"{i+1}. {q}"
#                 )

import streamlit as st
import subprocess
import tempfile
import os
import training


# ====================================
# CSS
# ====================================
def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# ====================================
# SESSION
# ====================================
if "easy_done" not in st.session_state:
    st.session_state.easy_done = False

if "medium_done" not in st.session_state:
    st.session_state.medium_done = False


# ====================================
# QUESTIONS
# ====================================
aptitude_questions = [

    {
        "question": "A train 120 meters long passes a pole in 6 seconds. Find speed?",
        "options": ["72 km/hr", "60 km/hr", "80 km/hr", "90 km/hr"],
        "answer": "72 km/hr"
    },

    {
        "question": "Simple interest on Rs.5000 at 10% for 2 years?",
        "options": ["1000", "1200", "1500", "800"],
        "answer": "1000"
    },

    {
        "question": "25% of 800?",
        "options": ["100", "200", "300", "400"],
        "answer": "200"
    },

    {
        "question": "Average of 10,20,30,40,50?",
        "options": ["20", "30", "40", "50"],
        "answer": "30"
    },

    {
        "question": "Compound interest on 1000 for 2 years at 10%?",
        "options": ["210", "220", "200", "250"],
        "answer": "210"
    }

] * 3


reasoning_questions = [

    {
        "question": "Find next: 2,6,12,20,30,?",
        "options": ["40", "42", "44", "46"],
        "answer": "42"
    },

    {
        "question": "If CAT = DBU then DOG = ?",
        "options": ["EPH", "EOH", "FPH", "DPH"],
        "answer": "EPH"
    },

    {
        "question": "Clock shows 3:15. Angle between hands?",
        "options": ["0", "7.5", "15", "30"],
        "answer": "7.5"
    },

    {
        "question": "Odd one out?",
        "options": ["Square", "Circle", "Triangle", "Lion"],
        "answer": "Lion"
    },

    {
        "question": "A is brother of B. B is sister of C. Relation?",
        "options": ["Brother", "Sister", "Father", "Mother"],
        "answer": "Brother"
    }

] * 3


communication_questions = [

    {
        "question": "Choose correct sentence",
        "options": [
            "He go to school",
            "He goes to school",
            "He going school",
            "He gone school"
        ],
        "answer": "He goes to school"
    },

    {
        "question": "Synonym of Abundant?",
        "options": ["Scarce", "Plenty", "Weak", "Tiny"],
        "answer": "Plenty"
    },

    {
        "question": "Antonym of Brave?",
        "options": ["Coward", "Hero", "Strong", "Leader"],
        "answer": "Coward"
    },

    {
        "question": "Choose correct article",
        "options": ["a apple", "an apple", "the apple", "no article"],
        "answer": "an apple"
    },

    {
        "question": "Past tense of Begin?",
        "options": ["Begun", "Began", "Begin", "Begins"],
        "answer": "Began"
    }

] * 3


# ====================================
# REAL TECHNICAL QUESTIONS
# ====================================
technical_questions = [

    "Explain the difference between list and tuple in Python.",
    "What is OOPs concept?",
    "Difference between SQL and NoSQL?",
    "What is API and REST API?",
    "Explain inheritance in Python.",
    "Difference between == and = operator?",
    "What is a database primary key?",
    "What is encapsulation?",
    "Difference between frontend and backend?",
    "Explain HTTP and HTTPS.",
    "What is cloud computing?",
    "What are Python libraries?",
    "Explain exception handling in Python.",
    "Difference between compiler and interpreter?",
    "What is Git and GitHub?"
]


# ====================================
# REAL HR QUESTIONS
# ====================================
hr_questions = [

    "Tell me about yourself.",
    "Why should we hire you?",
    "What are your strengths?",
    "What are your weaknesses?",
    "Where do you see yourself in 5 years?",
    "Why do you want to join our company?",
    "Explain one challenging situation you faced.",
    "Are you comfortable working in a team?",
    "What motivates you?",
    "Describe your leadership skills.",
    "Why did you choose this career?",
    "How do you handle pressure?",
    "What are your career goals?",
    "Are you willing to relocate?",
    "Do you have any questions for us?"
]


# ====================================
# QUIZ
# ====================================
def show_quiz(title, questions):

    st.subheader(title)

    answers = []

    score = 0

    for i, q in enumerate(questions):

        st.write(f"Q{i+1}. {q['question']}")

        ans = st.radio(
            "Choose Answer",
            q["options"],
            index=None,
            key=f"{title}_{i}"
        )

        answers.append(ans)

        if ans == q["answer"]:
            score += 1

        st.markdown("---")

    if st.button(f"Submit {title}"):

        if None in answers:

            st.error(
                "Please answer all the questions before submitting."
            )

            return False

        st.success(
            f"Score : {score}/{len(questions)}"
        )

        return True

    return False


# ====================================
# CODE EXECUTION
# ====================================
def run_python_code(code):

    try:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".py",
            mode="w"
        ) as f:

            f.write(code)

            filename = f.name

        result = subprocess.run(
            ["python", filename],
            capture_output=True,
            text=True,
            timeout=5
        )

        os.remove(filename)

        if result.stderr:
            return False, result.stderr.strip()

        return True, result.stdout.strip()

    except Exception as e:
        return False, str(e)


# ====================================
# CODING
# ====================================
def coding_problem(level):

    problems = {

        "Easy": {

            "title": "Two Sum",

            "statement":
            """
Given nums = [2,7,11,15]
target = 9

Expected Output:
[0, 1]
            """,

            "expected": "[0, 1]"
        },


        "Medium": {

            "title": "Palindrome",

            "statement":
            """
Input = madam

Expected Output:
True
            """,

            "expected": "True"
        },


        "Hard": {

            "title": "Longest Substring",

            "statement":
            """
Input = abcabcbb

Expected Output:
3
            """,

            "expected": "3"
        }
    }

    p = problems[level]

    st.subheader(
        f"{level} : {p['title']}"
    )

    st.code(
        p["statement"]
    )

    language = st.selectbox(

        "Choose Language",

        [
            "Python",
            "Java",
            "C",
            "C++",
            "JavaScript",
            "Go",
            "PHP"
        ],

        key=f"lang_{level}"
    )

    code = st.text_area(

        "Write Your Code",

        height=300,

        key=f"code_{level}"
    )

    if st.button(
        f"Run {level}",
        key=f"run_{level}"
    ):

        if code.strip() == "":

            st.error(
                "Code cannot be empty"
            )

            return

        if language != "Python":

            st.warning(
                "Currently Python execution enabled."
            )

            return

        success, output = run_python_code(
            code
        )

        if not success:

            st.error(
                f"Compilation Error:\n{output}"
            )

            return

        st.write(
            f"Your Output : {output}"
        )

        if output == p["expected"]:

            st.success(
                "✅ Test Cases Passed"
            )

            st.session_state[
                f"{level}_pass"
            ] = True

        else:

            st.error(
                "❌ Test Cases Failed"
            )

    if st.button(
        f"Submit {level}",
        key=f"submit_{level}"
    ):

        if not st.session_state.get(
            f"{level}_pass",
            False
        ):

            st.error(
                "Pass testcases first."
            )

            return

        st.success(
            "Solution Submitted"
        )

        if level == "Easy":
            st.session_state.easy_done = True

        if level == "Medium":
            st.session_state.medium_done = True


# ====================================
# MAIN
# ====================================
def main():

    st.title(
        "📚 Training & Assessment Portal"
    )

    section = st.selectbox(

        "Choose Section",

        [
            "Select",
            "Preparation Categories",
            "Technical & HR Assessment"
        ]
    )

    # ====================================
    # PREPARATION
    # ====================================
    if section == "Preparation Categories":
        

        category = st.selectbox(

            "Choose Category",

            [
                "Select",
                "Aptitude",
                "Reasoning",
                "Communication",
                "Coding Challenge"
            ]
        )

        if category == "Aptitude":

            show_quiz(
                "Aptitude Test",
                aptitude_questions
            )

        elif category == "Reasoning":

            show_quiz(
                "Reasoning Test",
                reasoning_questions
            )

        elif category == "Communication":

            show_quiz(
                "Communication Test",
                communication_questions
            )

        elif category == "Coding Challenge":

            c1, c2, c3 = st.columns(3)

            with c1:

                if st.button("Easy"):
                    st.session_state.level = "Easy"

            with c2:

                if st.button("Medium"):

                    if not st.session_state.easy_done:

                        st.error(
                            "First solve Easy challenge."
                        )

                    else:

                        st.session_state.level = "Medium"

            with c3:

                if st.button("Hard"):

                    if not st.session_state.medium_done:

                        st.error(
                            "First solve Medium challenge."
                        )

                    else:

                        st.session_state.level = "Hard"

            if "level" in st.session_state:

                coding_problem(
                    st.session_state.level
                )

    # ====================================
    # TECHNICAL + HR
    # ====================================
    elif section == "Technical & HR Assessment":

        module = st.selectbox(

            "Choose Module",

            [
                "Select",
                "Resume Building",
                "Technical Interview",
                "HR Interview"
            ]
        )

        # ====================================
        # RESUME
        # ====================================
        if module == "Resume Building":

            st.info("""

1. Add Name + Contact

2. Professional Summary

3. Technical Skills

4. Education

5. Projects

6. Internship

7. Certifications

8. Achievements

9. Strengths

10. ATS Format

11. Action Words

12. Grammar Check

13. One Page

14. PDF Format

15. Review
            """)

        # ====================================
        # TECHNICAL
        # ====================================
        elif module == "Technical Interview":

            st.subheader("💻 Technical Interview Questions")

            for i, q in enumerate(technical_questions):

                st.info(f"{i+1}. {q}")

        # ====================================
        # HR
        # ====================================
        elif module == "HR Interview":

            st.subheader("🧑‍💼 HR Interview Questions")

            for i, q in enumerate(hr_questions):

                st.success(f"{i+1}. {q}")