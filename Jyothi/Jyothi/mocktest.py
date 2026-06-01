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
import time
import mocktest
from streamlit_autorefresh import st_autorefresh


def main():

    st.set_page_config(
        page_title="Mock Test Portal",
        layout="wide"
    )

    st_autorefresh(interval=1000, key="timer")

    questions = [

        # ================= APTITUDE =================
        {"category":"Aptitude","question":"25% of 200 = ?","options":["25","50","75","100"],"answer":"50"},
        {"category":"Aptitude","question":"15 + 25 = ?","options":["30","35","40","45"],"answer":"40"},
        {"category":"Aptitude","question":"12 × 8 = ?","options":["86","96","106","92"],"answer":"96"},
        {"category":"Aptitude","question":"144 ÷ 12 = ?","options":["10","12","14","16"],"answer":"12"},
        {"category":"Aptitude","question":"20% of 500 = ?","options":["50","100","150","200"],"answer":"100"},
        {"category":"Aptitude","question":"Square of 9?","options":["72","81","91","99"],"answer":"81"},
        {"category":"Aptitude","question":"10% of 300 = ?","options":["20","30","40","50"],"answer":"30"},
        {"category":"Aptitude","question":"18 + 27 = ?","options":["35","45","55","40"],"answer":"45"},
        {"category":"Aptitude","question":"50 × 2 = ?","options":["100","120","90","80"],"answer":"100"},
        {"category":"Aptitude","question":"1000 ÷ 10 = ?","options":["10","100","1000","50"],"answer":"100"},

        # ================= REASONING =================
        {"category":"Reasoning","question":"A is taller than B, B taller than C. Who is tallest?","options":["A","B","C","Cannot say"],"answer":"A"},
        {"category":"Reasoning","question":"2,4,6,8, ?","options":["9","10","12","14"],"answer":"10"},
        {"category":"Reasoning","question":"Odd one out?","options":["Dog","Cat","Lion","Car"],"answer":"Car"},
        {"category":"Reasoning","question":"Monday comes after?","options":["Sunday","Tuesday","Friday","Saturday"],"answer":"Sunday"},
        {"category":"Reasoning","question":"1,3,5,7, ?","options":["8","9","10","11"],"answer":"9"},
        {"category":"Reasoning","question":"Book is to Reading, Pen is to?","options":["Writing","Eating","Sleeping","Walking"],"answer":"Writing"},
        {"category":"Reasoning","question":"Find next: A,C,E, ?","options":["F","G","H","I"],"answer":"G"},
        {"category":"Reasoning","question":"7,14,21, ?","options":["25","28","35","42"],"answer":"28"},
        {"category":"Reasoning","question":"If CAT = 3, DOG = ?","options":["2","3","4","5"],"answer":"3"},
        {"category":"Reasoning","question":"Mirror of LEFT?","options":["TFEL","LEFT","FLET","TELF"],"answer":"TFEL"},

        # ================= COMMUNICATION =================
        {"category":"Communication","question":"Choose correct sentence.","options":["She go school","She goes school","She goes to school","She going school"],"answer":"She goes to school"},
        {"category":"Communication","question":"Opposite of Happy?","options":["Sad","Fast","Big","Cold"],"answer":"Sad"},
        {"category":"Communication","question":"Plural of Child?","options":["Childs","Children","Childes","Kids"],"answer":"Children"},
        {"category":"Communication","question":"Synonym of Quick?","options":["Slow","Fast","Late","Weak"],"answer":"Fast"},
        {"category":"Communication","question":"He ___ playing.","options":["is","are","am","be"],"answer":"is"},
        {"category":"Communication","question":"I ___ a student.","options":["is","am","are","be"],"answer":"am"},
        {"category":"Communication","question":"Past tense of Go?","options":["Gone","Went","Going","Goed"],"answer":"Went"},
        {"category":"Communication","question":"Opposite of Strong?","options":["Weak","Tall","Fast","Hard"],"answer":"Weak"},
        {"category":"Communication","question":"Choose correct word.","options":["Their","There","They","Them"],"answer":"Their"},
        {"category":"Communication","question":"Synonym of Smart?","options":["Intelligent","Weak","Lazy","Slow"],"answer":"Intelligent"},

        # ================= CODING =================
        {"category":"Coding","question":"Python output function?","options":["echo()","print()","show()","write()"],"answer":"print()"},
        {"category":"Coding","question":"HTML stands for?","options":["Hyper Text Markup Language","High Text Machine Language","Home Tool Markup Language","None"],"answer":"Hyper Text Markup Language"},
        {
            "category":"Coding",
            "question":"What is output?\n\nfor i in range(3): print(i)",
            "options":["0 1 2","1 2 3","0 1 2 3","Error"],
            "answer":"0 1 2"
        },
        {"category":"Coding","question":"JavaScript constant keyword?","options":["var","let","const","new"],"answer":"const"},
        {"category":"Coding","question":"CSS stands for?","options":["Cascading Style Sheets","Computer Style Sheets","Creative Style Sheets","None"],"answer":"Cascading Style Sheets"},
        {
            "category":"Coding",
            "question":"Which code prints 10?",
            "options":[
                "print(5 + 5)",
                "print(10 + 1)",
                "print(20 - 5)",
                "print(2 * 3)"
            ],
            "answer":"print(5 + 5)"
        },
        {"category":"Coding","question":"Text datatype?","options":["int","float","str","bool"],"answer":"str"},
        {"category":"Coding","question":"Python framework?","options":["Django","React","Bootstrap","Node"],"answer":"Django"},
        {
            "category":"Coding",
            "question":"What is output?\n\nprint(2 + 3 * 2)",
            "options":["10","8","7","12"],
            "answer":"8"
        },
        {"category":"Coding","question":"Function keyword?","options":["func","define","def","function"],"answer":"def"}

    ]

    sections = {
        "Aptitude": (0,10),
        "Reasoning": (10,20),
        "Communication": (20,30),
        "Coding": (30,40)
    }

    # =====================================================
    # SESSION
    # =====================================================

    if "current" not in st.session_state:
        st.session_state.current = 0

    if "section" not in st.session_state:
        st.session_state.section = "Aptitude"

    if "answers" not in st.session_state:
        st.session_state.answers = {}

    if "submitted" not in st.session_state:
        st.session_state.submitted = False

    if "started" not in st.session_state:
        st.session_state.started = False

    if "start_time" not in st.session_state:
        st.session_state.start_time = None

    # =====================================================
    # START SCREEN
    # =====================================================

    if not st.session_state.started:

        st.title("Mock Test Portal")
        st.write("Click below to start your exam")

        if st.button("Start Exam"):
            st.session_state.started = True
            st.session_state.start_time = time.time()
            st.rerun()

        st.stop()

    # =====================================================
    # TIMER
    # =====================================================

    TOTAL_TIME = 900

    elapsed = int(
        time.time() -
        st.session_state.start_time
    )

    remaining = TOTAL_TIME - elapsed

    if remaining <= 0:
        remaining = 0
        st.session_state.submitted = True

    # =====================================================
    # EXAM
    # =====================================================

    if not st.session_state.submitted:

        mins = remaining // 60
        secs = remaining % 60

        attempted = len(
            st.session_state.answers
        )

        st.title("Mock Test Portal")

        st.subheader(
            f"Time Left : {mins}:{secs:02d}"
        )

        st.write(
            f"### Attempted : {attempted}/40"
        )

        aptitude_done = all(
            i in st.session_state.answers
            for i in range(0,10)
        )

        reasoning_done = all(
            i in st.session_state.answers
            for i in range(10,20)
        )

        communication_done = all(
            i in st.session_state.answers
            for i in range(20,30)
        )

        c1, c2, c3, c4 = st.columns(4)

        if c1.button(
            "Aptitude",
            use_container_width=True
        ):
            st.session_state.section = "Aptitude"
            st.session_state.current = 0
            st.rerun()

        if c2.button(
            "Reasoning",
            disabled=not aptitude_done,
            use_container_width=True
        ):
            st.session_state.section = "Reasoning"
            st.session_state.current = 0
            st.rerun()

        if c3.button(
            "Communication",
            disabled=not reasoning_done,
            use_container_width=True
        ):
            st.session_state.section = "Communication"
            st.session_state.current = 0
            st.rerun()

        if c4.button(
            "Coding",
            disabled=not communication_done,
            use_container_width=True
        ):
            st.session_state.section = "Coding"
            st.session_state.current = 0
            st.rerun()

        start, end = sections[
            st.session_state.section
        ]

        question_index = (
            start +
            st.session_state.current
        )

        q = questions[
            question_index
        ]

        st.write(
            f"### {q['category']}"
        )

        st.write(
            f"Q{question_index+1}. {q['question']}"
        )

        previous_answer = (
            st.session_state.answers.get(
                question_index
            )
        )

        radio_index = None

        if previous_answer:

            radio_index = q[
                "options"
            ].index(
                previous_answer
            )

        selected = st.radio(
            "Choose Answer",
            q["options"],
            index=radio_index
        )

        if selected:

            st.session_state.answers[
                question_index
            ] = selected

        p, n, s = st.columns(3)

        if p.button("Previous"):

            if st.session_state.current > 0:

                st.session_state.current -= 1
                st.rerun()

        if n.button("Next"):

            if st.session_state.current < 9:

                st.session_state.current += 1
                st.rerun()

        if s.button("Submit"):

            if attempted < 40:

                st.error(
                    "Please attempt all questions before submitting."
                )

            else:

                st.session_state.submitted = True
                st.rerun()

    # =====================================================
    # RESULT
    # =====================================================

    else:

        st.title("Mock Test Completed")

        score = 0

        for i, q in enumerate(
            questions
        ):

            if (
                st.session_state.answers.get(i)
                ==
                q["answer"]
            ):

                score += 1

        percentage = (
            score / 40
        ) * 100

        st.success(
            f"Score : {score}/40"
        )

        st.info(
            f"Percentage : {percentage:.2f}%"
        )
        if st.button(
            "Restart Test"
            ):
            st.session_state.current = 0
            st.session_state.section = "Aptitude"
            st.session_state.answers = {}
            st.session_state.submitted = False
            st.session_state.started = True
            st.session_state.start_time = time.time()
            st.rerun()
            if __name__ == "__main__":
                main()