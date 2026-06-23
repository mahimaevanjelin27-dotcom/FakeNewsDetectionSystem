import streamlit as st
import joblib

# Load model and vectorizer
model = joblib.load("fake_news_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Page setup
st.set_page_config(
    page_title="Fake News Detection",
    page_icon="📰",
    layout="wide"
)

# CSS Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f5f7fa, #e8f0fe);
}

.main-title {
    text-align: center;
    color: #1f4e79;
    font-size: 45px;
    font-weight: bold;
}

.sub-title {
    text-align: center;
    color: #555;
    font-size: 18px;
    margin-bottom: 30px;
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 40px;
    font-size: 14px;
}

.stButton > button {
    background-color: #1f4e79;
    color: white;
    border-radius: 12px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #163b5c;
    color: white;
}

textarea {
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-title">📰 Fake News Detection System</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Detect whether a news article is REAL or FAKE using Machine Learning</div>',
    unsafe_allow_html=True
)

# Sidebar
st.sidebar.title("📌 About Project")
st.sidebar.info("""
This app predicts whether a news article is **REAL** or **FAKE**.

### Technologies Used
- Python
- Streamlit
- Scikit-learn
- TF-IDF Vectorizer
- Machine Learning
""")

st.sidebar.success("Created by Mahima Evanjelin")

# Sample news
real_news = """The government has announced a new education policy aimed at improving digital learning in schools and colleges."""

fake_news = """NASA confirmed that aliens have landed on Earth and will give free smartphones to every person next week."""

if "news_text" not in st.session_state:
    st.session_state.news_text = ""

# Layout
left, right = st.columns([2, 1])

with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("📝 Enter News Article")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📰 Load Real Sample"):
            st.session_state.news_text = real_news

    with col2:
        if st.button("🚫 Load Fake Sample"):
            st.session_state.news_text = fake_news

    with col3:
        if st.button("🧹 Clear"):
            st.session_state.news_text = ""

    news = st.text_area(
        "Paste news content here:",
        height=250,
        key="news_text"
    )

    predict_btn = st.button("🔍 Predict News", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🚀 Features")
    st.write("✅ Real-time prediction")
    st.write("✅ ML-based classification")
    st.write("✅ TF-IDF text processing")
    st.write("✅ Sample news testing")
    st.write("✅ User-friendly interface")

    st.subheader("📊 Project Info")
    st.metric("Model", "ML Classifier")
    st.metric("Input", "News Text")
    st.metric("Output", "Real / Fake")

    st.markdown('</div>', unsafe_allow_html=True)

# Prediction
if predict_btn:
    if news.strip() == "":
        st.warning("⚠️ Please enter or load some news text.")
    else:
        news_vector = vectorizer.transform([news])
        prediction = model.predict(news_vector)

        st.divider()
        st.subheader("Prediction Result")

        if prediction[0] == "REAL":
            st.success("✅ Prediction: REAL NEWS")
            st.balloons()
        else:
            st.error("❌ Prediction: FAKE NEWS")

# Footer
st.markdown("""
<div class="footer">
Made with ❤️ by <b>Mahima Evanjelin</b><br>
Fake News Detection using Machine Learning
</div>
""", unsafe_allow_html=True)