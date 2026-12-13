import streamlit as st
import random

# CONFIGURATION
st.set_page_config(
    page_title="مسابقة اللغة العربية",
    page_icon="📚",
    layout="centered"
)

# STYLE
st.markdown("""
<style>
.main {
    direction: rtl;
    text-align: right;
}
h1, h2, h3 {
    text-align: center;
    color: #176B5B;
}
.stButton button {
    width: 100%;
    background-color: #176B5B;
    color: white;
    border-radius: 10px;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

st.title("📚 مسابقة اللغة العربية")
st.subheader("المشتقات في اللغة العربية")

st.info(
    "اختبر معلوماتك في اسم الفاعل، "
    "واسم المفعول، واسمي الزمان والمكان، واسم الآلة."
)

# QUESTIONS
questions = [

    # اسم الفاعل
    {
        "lesson": "اسم الفاعل",
        "q": "ما اسم الفاعل من الفعل كتب؟",
        "options": ["كاتب", "مكتوب", "كتاب", "مكتب"],
        "answer": "كاتب"
    },
    {
        "lesson": "اسم الفاعل",
        "q": "ما اسم الفاعل من الفعل استخرج؟",
        "options": ["مستخرج", "مخرج", "خارج", "مستخرج منه"],
        "answer": "مستخرج"
    },
    {
        "lesson": "اسم الفاعل",
        "q": "ما اسم الفاعل من الفعل قرأ؟",
        "options": ["مقروء", "قارئ", "قراءة", "مقرأ"],
        "answer": "قارئ"
    },
    {
        "lesson": "اسم الفاعل",
        "q": "حدد اسم الفاعل في الجملة: التلميذ مجتهد.",
        "options": ["التلميذ", "مجتهد", "في", "الجملة"],
        "answer": "مجتهد"
    },

    # اسم المفعول
    {
        "lesson": "اسم المفعول",
        "q": "ما اسم المفعول من الفعل كتب؟",
        "options": ["كاتب", "مكتوب", "كتاب", "كتابة"],
        "answer": "مكتوب"
    },
    {
        "lesson": "اسم المفعول",
        "q": "ما اسم المفعول من الفعل حفظ؟",
        "options": ["حافظ", "محفوظ", "حفيظ", "حفظ"],
        "answer": "محفوظ"
    },
    {
        "lesson": "اسم المفعول",
        "q": "ما اسم المفعول من الفعل استعمل؟",
        "options": ["مستعمِل", "مستعمَل", "عامل", "استعمال"],
        "answer": "مستعمَل"
    },
    {
        "lesson": "اسم المفعول",
        "q": "حدد اسم المفعول في الجملة: الباب مفتوح.",
        "options": ["الباب", "مفتوح", "في", "باب"],
        "answer": "مفتوح"
    },

    # اسم الزمان والمكان
    {
        "lesson": "اسم الزمان والمكان",
        "q": "ما اسم المكان من الفعل لعب؟",
        "options": ["لاعب", "ملعب", "ملعوب", "لعبة"],
        "answer": "ملعب"
    },
    {
        "lesson": "اسم الزمان والمكان",
        "q": "ما اسم المكان من الفعل سكن؟",
        "options": ["ساكن", "مسكن", "مسكون", "سكن"],
        "answer": "مسكن"
    },
    {
        "lesson": "اسم الزمان والمكان",
        "q": "ما اسم الزمان من الفعل وعد؟",
        "options": ["واعد", "موعد", "موعود", "وعد"],
        "answer": "موعد"
    },
    {
        "lesson": "اسم الزمان والمكان",
        "q": "ما اسم المكان من الفعل جلس؟",
        "options": ["جالس", "مجلس", "جلوس", "جليس"],
        "answer": "مجلس"
    },

    # اسم الآلة
    {
        "lesson": "اسم الآلة",
        "q": "ما اسم الآلة من الفعل نشر؟",
        "options": ["ناشر", "منشار", "منشور", "نشارة"],
        "answer": "منشار"
    },
    {
        "lesson": "اسم الآلة",
        "q": "ما اسم الآلة التي نستعملها للفتح؟",
        "options": ["فاتح", "مفتوح", "مفتاح", "فتح"],
        "answer": "مفتاح"
    },
    {
        "lesson": "اسم الآلة",
        "q": "ما اسم الآلة من الفعل برد؟",
        "options": ["بارد", "مبرد", "برودة", "مبروَد"],
        "answer": "مبرد"
    },
    {
        "lesson": "اسم الآلة",
        "q": "أي كلمة تمثل اسم آلة؟",
        "options": ["كاتب", "مكتوب", "مطرقة", "مكتبة"],
        "answer": "مطرقة"
    }
]

# SESSION STATE INITIALIZATION
if "started" not in st.session_state:
    st.session_state.started = False

if "finished" not in st.session_state:
    st.session_state.finished = False

# START SCREEN
if not st.session_state.started:

    st.header("مرحبا بك في المسابقة 🌟")

    name = st.text_input("اسم المتسابق:")

    level = st.selectbox(
        "اختر الدرس:",
        [
            "جميع الدروس",
            "اسم الفاعل",
            "اسم المفعول",
            "اسم الزمان والمكان",
            "اسم الآلة"
        ]
    )

    number = st.selectbox(
        "عدد الأسئلة:",
        [5, 10, 15, 16]
    )

    if st.button("🚀 ابدأ المسابقة"):

        if not name.strip():
            st.warning("المرجو إدخال اسم المتسابق.")
        else:

            selected = (
                questions if level == "جميع الدروس"
                else [q for q in questions
                      if q["lesson"] == level]
            )

            st.session_state.name = name
            st.session_state.level = level
            st.session_state.quiz_questions = random.sample(
                selected,
                min(number, len(selected))
            )

            st.session_state.started = True
            st.session_state.finished = False
            st.rerun()

# QUIZ SCREEN
elif not st.session_state.finished:

    st.header("✍️ أجب عن الأسئلة")

    st.write(f"المتسابق: {st.session_state.name}")

    quiz_questions = st.session_state.quiz_questions

    with st.form("arabic_quiz_form"):

        answers = []

        for i, q in enumerate(quiz_questions):

            st.markdown("---")
            st.subheader(f"السؤال {i + 1}")

            st.caption(q["lesson"])
            st.write(q["q"])

            choice = st.radio(
                "اختر الإجابة الصحيحة:",
                q["options"],
                index=None,
                key=f"answer_{i}"
            )

            answers.append(choice)

        submitted = st.form_submit_button(
            "إنهاء المسابقة وتصحيح الإجابات"
        )

    if submitted:

        score = sum(
            answers[i] == q["answer"]
            for i, q in enumerate(quiz_questions)
        )

        st.session_state.answers = answers
        st.session_state.score = score
        st.session_state.finished = True

        st.rerun()

# RESULT SCREEN
else:

    quiz_questions = st.session_state.quiz_questions

    score = st.session_state.score
    total = len(quiz_questions)

    st.balloons()

    st.header("🏆 النتيجة النهائية")

    st.subheader(
        f"أحسنت يا {st.session_state.name}!"
    )

    st.metric(
        "النقطة المحصل عليها",
        f"{score} / {total}"
    )

    st.progress(score / total)

    percentage = score / total * 100

    st.write(f"النسبة المئوية: {percentage:.1f}%")

    if percentage >= 90:
        st.success("ممتاز! أحسنت وأبدعت 🌟")
    elif percentage >= 70:
        st.success("جيد جدا! واصل الاجتهاد 👏")
    elif percentage >= 50:
        st.warning("مقبول، تحتاج إلى المزيد من المراجعة.")
    else:
        st.error("حاول مرة أخرى، فأنت قادر على النجاح.")

    st.header("📝 تصحيح الإجابات")

    for i, q in enumerate(quiz_questions):

        st.markdown("---")
        st.write(f"**السؤال {i + 1}: {q['q']}**")

        user_answer = st.session_state.answers[i]

        if user_answer == q["answer"]:
            st.success(f"إجابتك: {user_answer} ✅")
        else:
            st.error(
                f"إجابتك: {user_answer or 'لم تجب'}"
            )
            st.info(
                f"الإجابة الصحيحة: {q['answer']}"
            )

    st.markdown("---")

    if st.button("🔄 مسابقة جديدة"):

        st.session_state.started = False
        st.session_state.finished = False

        st.rerun()