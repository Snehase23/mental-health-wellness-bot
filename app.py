import random
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
import streamlit as st
import random
import datetime
# Mood tips dictionary
mood_tips = {
    "Happy": [
        "Keep smiling — your joy is contagious! 😊",
        "You're glowing today, don't let anyone dim that light!",
        "Spread your happiness like confetti! 🎉"
    ],
    "Sad": [
        "It's okay to feel sad sometimes. You're not alone. 💖",
        "Take a deep breath — this feeling will pass 🌤️",
        "Even the darkest night ends with sunrise ☀️"
    ],
    "Angry": [
        "Breathe in. Breathe out. Let it go. 🧘‍♀️",
        "Your peace is more important than the argument 🕊️",
        "Anger is valid. So is choosing calm over chaos."
    ],
    "Anxious": [
        "You are safe. You are held. You are strong 🫂",
        "Take one step at a time. You’ve got this 💪",
        "Here’s a calming tip: try the 5-4-3-2-1 grounding method"
    ],
    "Exhausted": [
        "Rest isn’t a reward — it's a right. 😴",
        "You don’t have to do it all. Breathe. Reset.",
        "Your body is asking for love in the form of rest 💜"
    ],
    "Calm": [
        "Your peace is powerful 🌸",
        "Cherish this calm. You’ve earned it ✨",
        "Still waters run deep — so does your strength 💧"
    ]
}
# 📞 Mental Health Helplines in India
helplines = [
    {
        "name": "iCall (TISS Mumbai)",
        "phone": "+91 9152987821",
        "description": "Free, confidential mental health support via call or email."
    },
    {
        "name": "Vandrevala Foundation",
        "phone": "1860 2662 345 / 1800 2333 330",
        "description": "24x7 mental health helpline in English, Hindi & regional languages."
    },
    {
        "name": "AASRA",
        "phone": "91-9820466726",
        "description": "Suicide prevention helpline. Available 24x7."
    },
    {
        "name": "Fortis Stress Helpline",
        "phone": "+91 8376804102",
        "description": "Mental health support by Fortis healthcare professionals."
    },
    {
        "name": "Kiran Mental Health Helpline (Govt. of India)",
        "phone": "1800-599-0019",
        "description": "24/7 toll-free national helpline for mental health assistance."
    }
]

# Setup
st.set_page_config(page_title="Mental Health Wellness Bot")
st.title("🧠 Mental Health Wellness Bot")
st.markdown("Ask anything related to anxiety, depression, sleep, etc.")

# Load PDF and create vector store (only once)
@st.cache_resource
def load_bot():
    loader = PyPDFLoader("Anxiety-Depression-Student-Workbook.pdf")
    pages = loader.load()

    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    documents = splitter.split_documents(pages)

    embedding = HuggingFaceEmbeddings()
    db = Chroma.from_documents(documents, embedding)
    return db

db = load_bot()

# Input from user
query = st.text_input("💬 Type your question below:")

# Answer
if query:
    results = db.similarity_search(query, k=3)
    st.markdown("### ✅ Answer from the workbook:")
    for i, doc in enumerate(results):
        st.markdown(f"**Chunk {i+1}:** {doc.page_content}")
        import random  # Add this at the top if not already there

# ✨ Motivational quotes list
motivational_quotes = [
    "You are stronger than you think.",
    "Every day may not be good, but there is something good in every day.",
    "Breathe. You’re doing better than you think.",
    "Difficult roads often lead to beautiful destinations.",
    "Progress, not perfection.",
    "It’s okay to not be okay — you’re still growing.",
    "The comeback is always stronger than the setback.",
    "Your story isn’t over yet. Keep going.",
    "You’ve survived 100% of your bad days so far.",
    "Small steps every day lead to big changes."
]

st.markdown("---")
st.subheader("💬 Need a little motivation?")

# Initialize the quote variable in session
if "quote" not in st.session_state:
    st.session_state.quote = ""

# Button to get a new quote
if st.button("✨ Give me a motivational quote"):
    st.session_state.quote = random.choice(motivational_quotes)
st.markdown("---")

# Display the quote if available
if st.session_state.quote:
    st.markdown(f"""
    <div style="background-color:#222; padding:15px; border-left:5px solid #6f42c1; border-radius:5px; margin-top:10px;">
      <span style="color:#fff; font-size:18px;"><b>{st.session_state.quote}</b></span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
st.subheader("🧠 Mood Tracker")

mood = st.selectbox("How are you feeling right now?", ["🙂 Happy", "😢 Sad", "😠 Angry", "😰 Anxious", "😴 Exhausted", "🤍 Calm"])

if st.button("Submit Mood"):
    clean_mood = mood.split()[-1]
    response = random.choice(mood_tips[clean_mood])
    st.success(f"Thanks for sharing how you feel! Don't worry here's something for you:")
    st.info(response)
   
    with open("mood_log.txt", "a") as file:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        file.write(f"{now} - {clean_mood}\n")
st.markdown("---")
st.subheader("❓ Query Corner – Ask What Matters Most")

queries = [
    "How do I handle overthinking?",
    "What is grounding?",
    "How to manage panic attacks?",
    "What to do during a breakdown?",
    "How do I sleep better when anxious?",
    "How to reduce over-alertness?",
    "What to do when I feel hopeless?",
    "How do I stop racing thoughts?",
    "Why do I feel disconnected?",
    "How do I calm my body quickly?"
]

# UI
selected_query = st.selectbox("Choose a question", queries)
if st.button("Get Answer"):
    docs = db.max_marginal_relevance_search(selected_query, k=3)  # using better RAG
    if docs:
        answer = docs[0].page_content # first best match, limit characters
        st.info(f"**Answer:** {answer}")
        st.caption("📖 Source: CAPS Getting Unstuck Workbook")
    else:
        st.warning("Sorry! I couldn't find a relevant answer.")
    

import time

st.markdown("---")
st.subheader("🫁 Calm Your Mind with a Breathing Exercise")

st.markdown("""
Sometimes, all your mind really needs is your breath.  
In just **one minute**, you can reset your nervous system,
calm racing thoughts, and regain control over your emotions thus feeling grounded.  

**Before you scroll away — gift yourself this pause.**
            Let your breath remind you: _You are safe. You are present. You are okay._
             
Just follow the circle — inhale, hold, exhale.
             You deserve this moment.
""")

if st.button("🌀 Start Visual Breathing"):
    for cycle in range(2):  # 2 cycles = ~1 minute
        st.markdown("<h2 style='text-align: center; color: #4CAF50;'>Inhale...</h2>", unsafe_allow_html=True)
        st.markdown("<div style='text-align:center;'><div style='width:100px;height:100px;border-radius:50%;background:#AEDFF7;margin:auto;transition:all 2s ease-in-out;'></div></div>", unsafe_allow_html=True)
        time.sleep(4)

        st.markdown("<h2 style='text-align: center; color: #FF9800;'>Hold...</h2>", unsafe_allow_html=True)
        time.sleep(4)

        st.markdown("<h2 style='text-align: center; color: #f44336;'>Exhale...</h2>", unsafe_allow_html=True)
        st.markdown("<div style='text-align:center;'><div style='width:40px;height:40px;border-radius:50%;background:#FDCFD0;margin:auto;transition:all 2s ease-in-out;'></div></div>", unsafe_allow_html=True)
        time.sleep(4)

    st.success("That was a beautiful reset. Breathe like this whenever you feel overwhelmed 💖")

st.markdown("---")
st.subheader("📞 Mental Health Helplines in India")

for helpline in helplines:
    st.markdown(f"""
    <div style="background-color:#f4f4ff; padding:12px; margin-bottom:12px;
                border-left:5px solid #6c63ff; border-radius:8px;">
        <span style="color:#1a1a1a; font-size:16px;">
            <b>{helpline['name']}</b><br>
            ☎️ <b>{helpline['phone']}</b><br>
            <i>{helpline['description']}</i>
        </span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
st.markdown("---")
st.subheader("🌟 A Final Thought to Carry With You")

quote = """
<p style='
    font-size: 24px;
    font-style: italic;
    color: #00b894;
    text-align: center;
    line-height: 1.8;
'>
"You don't have to control your thoughts.<br>
You just have to stop letting them control you."<br>
<span style='font-size:18px;'>— <strong>Dan Millman</strong></span>
</p>
"""

st.markdown(quote, unsafe_allow_html=True)

