import streamlit as st
import pymongo
import os
from datetime import datetime
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Hybrid AI Tracker",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- LOAD SECRETS ---
load_dotenv()
MONGO_URI = os.getenv("MONGODB_URI")
HF_TOKEN = os.getenv("HF_TOKEN")

# --- CONFIGURATION ---
MODEL_NAME = "meta-llama/Llama-3.2-1B-Instruct"
DB_NAME = "hybrid_ai_tracker"

# --- CUSTOM CSS FOR BETTER UI ---
st.markdown("""
<style>
    /* CSS Variables for easy theming */
    :root {
        --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --secondary-gradient: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        --accent-color: #667eea;
        --accent-secondary: #764ba2;
        --text-color: #ffffff;
        --text-muted: #94a3b8;
        --card-bg: rgba(255,255,255,0.1);
        --card-border: rgba(255,255,255,0.1);
        --glass-bg: rgba(255,255,255,0.05);
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --error-color: #ef4444;
    }

    /* Main App Background - Enhanced with animated gradient */
    .stApp {
        background: radial-gradient(ellipse at top left, #1e293b 0%, #0f172a 50%, #020617 100%);
        color: var(--text-color);
        min-height: 100vh;
        animation: backgroundShift 20s ease-in-out infinite alternate;
    }

    @keyframes backgroundShift {
        0% { background: radial-gradient(ellipse at top left, #1e293b 0%, #0f172a 50%, #020617 100%); }
        100% { background: radial-gradient(ellipse at top right, #1e293b 0%, #0f172a 50%, #020617 100%); }
    }

    /* Metric Cards - Glass morphism with enhanced effects */
    .stMetric {
        background: linear-gradient(135deg, rgba(255,255,255,0.15) 0%, rgba(255,255,255,0.06) 100%);
        border-radius: 20px;
        padding: 24px;
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.18);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(255,255,255,0.1);
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        position: relative;
        overflow: hidden;
    }

    .stMetric::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: left 0.6s ease;
    }

    .stMetric:hover {
        transform: translateY(-6px) scale(1.02);
        box-shadow: 0 16px 48px rgba(102, 126, 234, 0.25), inset 0 1px 0 rgba(255,255,255,0.2);
        border-color: rgba(102, 126, 234, 0.4);
    }

    .stMetric:hover::before {
        left: 100%;
    }

    /* Primary Action Button - Advanced styling with ripple effect */
    .stButton>button {
        background: var(--primary-gradient);
        border: none;
        border-radius: 16px;
        padding: 16px 36px;
        font-weight: 800;
        font-size: 1.1rem;
        letter-spacing: 0.6px;
        color: white;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5), inset 0 1px 0 rgba(255,255,255,0.2);
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        position: relative;
        overflow: hidden;
        text-transform: uppercase;
    }

    .stButton>button::before {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        background: rgba(255,255,255,0.3);
        border-radius: 50%;
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }

    .stButton>button:hover {
        transform: translateY(-4px) scale(1.05);
        box-shadow: 0 12px 32px rgba(102, 126, 234, 0.6), inset 0 1px 0 rgba(255,255,255,0.3);
    }

    .stButton>button:active::before {
        width: 300px;
        height: 300px;
    }

    /* Headings - Enhanced with text shadows and animations */
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-color) !important;
        font-weight: 800;
        letter-spacing: -0.03em;
        text-shadow: 0 2px 4px rgba(0,0,0,0.5);
    }

    h1 {
        font-size: 3rem;
        background: linear-gradient(90deg, #fff 0%, #e2e8f0 50%, #cbd5e1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: textGlow 3s ease-in-out infinite alternate;
    }

    @keyframes textGlow {
        from { text-shadow: 0 2px 4px rgba(0,0,0,0.5); }
        to { text-shadow: 0 2px 10px rgba(102, 126, 234, 0.8); }
    }

    h2 {
        font-size: 2rem;
        margin-bottom: 1.2rem;
    }

    h3 {
        font-size: 1.5rem;
    }

    /* Expanders - Sleek design */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        border-radius: 16px;
        color: var(--text-color) !important;
        padding: 20px 24px;
        font-weight: 700;
        border: 1px solid rgba(255,255,255,0.15);
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }

    .streamlit-expanderHeader:hover {
        background: rgba(255,255,255,0.15);
        border-color: rgba(102, 126, 234, 0.4);
        transform: translateX(4px);
    }

    .streamlit-expanderContent {
        padding: 20px;
        background: rgba(255,255,255,0.02);
        border-radius: 0 0 16px 16px;
    }

    /* Insight Cards - Premium glass effect */
    .insight-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.15) 0%, rgba(255,255,255,0.06) 100%);
        border-radius: 24px;
        padding: 32px;
        margin: 20px 0;
        border: 1px solid rgba(255,255,255,0.2);
        backdrop-filter: blur(25px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(255,255,255,0.1);
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        position: relative;
    }

    .insight-card::after {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: var(--primary-gradient);
        border-radius: 24px 24px 0 0;
    }

    .insight-card:hover {
        transform: translateY(-8px) scale(1.01);
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.2), inset 0 1px 0 rgba(255,255,255,0.2);
        border-color: rgba(102, 126, 234, 0.3);
    }

    /* Hashtag Badges - Interactive and glowing */
    .hashtag {
        background: var(--primary-gradient);
        padding: 12px 24px;
        border-radius: 50px;
        margin: 8px;
        display: inline-block;
        font-weight: 700;
        font-size: 1rem;
        letter-spacing: 0.4px;
        color: white;
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.4);
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        cursor: pointer;
        position: relative;
    }

    .hashtag::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(45deg, rgba(255,255,255,0.1), rgba(255,255,255,0.3));
        border-radius: 50px;
        opacity: 0;
        transition: opacity 0.3s ease;
    }

    .hashtag:hover {
        transform: scale(1.1) translateY(-4px) rotate(2deg);
        box-shadow: 0 12px 28px rgba(102, 126, 234, 0.6);
    }

    .hashtag:hover::before {
        opacity: 1;
    }

    /* Text Area - Modern input styling */
    .stTextArea textarea {
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        border: 2px solid rgba(255,255,255,0.2);
        border-radius: 16px;
        color: var(--text-color);
        padding: 20px;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }

    .stTextArea textarea:focus {
        background: rgba(255,255,255,0.15);
        border-color: var(--accent-color);
        box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.2);
        outline: none;
        transform: scale(1.01);
    }

    .stTextArea textarea::placeholder {
        color: var(--text-muted);
        font-style: italic;
    }

    /* Progress Bar - Animated */
    .stProgress > div > div > div {
        background: var(--primary-gradient);
        border-radius: 12px;
        animation: progressPulse 2s ease-in-out infinite;
    }

    @keyframes progressPulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }

    /* Sidebar - Enhanced */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
        border-right: 2px solid rgba(255,255,255,0.1);
        box-shadow: inset -4px 0 8px rgba(0,0,0,0.2);
    }

    /* Status Messages - Color-coded */
    .stSuccess {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(16, 185, 129, 0.1));
        border-left: 4px solid var(--success-color);
    }

    .stWarning {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.2), rgba(245, 158, 11, 0.1));
        border-left: 4px solid var(--warning-color);
    }

    .stError {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.2), rgba(239, 68, 68, 0.1));
        border-left: 4px solid var(--error-color);
    }

    .stInfo {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.2), rgba(102, 126, 234, 0.1));
        border-left: 4px solid var(--accent-color);
    }

    /* Custom Scrollbar - Enhanced */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(255,255,255,0.05);
        border-radius: 6px;
    }

    ::-webkit-scrollbar-thumb {
        background: var(--primary-gradient);
        border-radius: 6px;
        border: 1px solid rgba(255,255,255,0.1);
    }

    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #7c8ff5, #8b63b8);
    }

    /* Loading Spinner */
    .stSpinner > div {
        border-color: var(--accent-color) transparent transparent transparent;
    }

    /* Smooth Animations for all elements */
    * {
        transition: all 0.3s ease;
    }

    /* Responsive Design - Improved */
    @media (max-width: 768px) {
        h1 {
            font-size: 2rem;
        }
        
        h2 {
            font-size: 1.5rem;
        }
        
        .stButton>button {
            padding: 14px 28px;
            font-size: 1rem;
        }
        
        .insight-card {
            padding: 24px;
            border-radius: 20px;
        }

        .hashtag {
            padding: 10px 20px;
            font-size: 0.9rem;
        }
    }

    @media (max-width: 480px) {
        .stApp {
            padding: 10px;
        }
        .insight-card {
            padding: 20px;
        }
        .stButton>button {
            padding: 12px 24px;
            font-size: 0.9rem;
        }
    }

    .ai-style-change-1 .st-emotion-cache-vfbfqe > div {
        color: white !important;
    }
    .ai-style-change-2 .st-emotion-cache-15jn9ue {
        color: whitesmoke !important;
    }
    .ai-style-change-4 .st-emotion-cache-h1zhg5 p {
        color: white !important;
    }
    .ai-style-change-5 .st-emotion-cache-tn0cau {
        color: white !important;
    }
    /* Additional text color fixes */
    .stMarkdown p {
        color: white !important;
    }
    .stText p {
        color: white !important;
    }
    [data-testid="stMarkdownContainer"] p {
        color: white !important;
    }
    /* Change textbox text color to black */
    .stTextArea textarea {
        color: black !important;
    }
</style>
""", unsafe_allow_html=True)

# --- DATABASE SETUP ---
@st.cache_resource
def get_mongo_client():
    try:
        client = pymongo.MongoClient(MONGO_URI)
        client.admin.command('ping') 
        return client
    except Exception as e:
        st.error(f"MongoDB Connection Failed: {e}")
        return None

client = get_mongo_client()
hf_client = InferenceClient(api_key=HF_TOKEN)

# --- ADVANCED AI LOGIC ---
def analyze_post(text):
    """Comprehensive AI analysis with hashtags, engagement & trend detection."""
    prompt = (
        f"<|begin_of_text|><|start_header_id|>system<|end_header_id|>\n"
        f"You are a social media analyst. Analyze this post comprehensively and return ONLY these exact lines:\n"
        f"Sentiment: <Positive|Negative|Neutral>\n"
        f"Emotion: <Happy|Excited|Sad|Angry|Neutral|Inspiring>\n"
        f"Category: <Technology|Business|Entertainment|Sports|Lifestyle|Health|News|Religion|Culture|Music>\n"
        f"Target Audience: <Teens|Young Adults|Adults|Professionals|All Ages>\n"
        f"Hashtags: <Extract all hashtags or suggest 3-5 relevant ones>\n"
        f"Engagement Potential: <High|Medium|Low>\n"
        f"Trend Score: <1-10>\n"
        f"Virality: <Yes|No>\n"
        f"Key Topics: <2-4 main topics>\n"
        f"<|eot_id|><|start_header_id|>user<|end_header_id|>\n"
        f"Analyze: {text}\n"
        f"<|eot_id|><|start_header_id|>assistant<|end_header_id|>"
    )
    try:
        response = hf_client.chat_completion(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=100,
            temperature=0.1
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        st.error(f"AI Error: {e}")
        return None

def parse_analysis(analysis_text):
    """Parse AI response into structured data."""
    result = {
        "sentiment": "Neutral",
        "emotion": "Neutral",
        "category": "Other",
        "audience": "All Ages",
        "hashtags": [],
        "engagement": "Medium",
        "trend_score": 5,
        "virality": "No",
        "topics": [],
        "full_response": analysis_text or ""
    }
    
    if not analysis_text:
        return result
    
    lines = analysis_text.strip().split('\n')
    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip().lower()
            value = value.strip()
            
            if "sentiment" in key:
                result["sentiment"] = value
            elif "emotion" in key:
                result["emotion"] = value
            elif "category" in key:
                result["category"] = value
            elif "audience" in key:
                result["audience"] = value
            elif "hashtag" in key:
                tags = [t.strip().replace("#", "") for t in value.split(',')]
                result["hashtags"] = tags[:5]
            elif "engagement" in key:
                result["engagement"] = value
            elif "trend" in key and "score" in key:
                try:
                    result["trend_score"] = int(value)
                except:
                    pass
            elif "viral" in key:
                result["virality"] = value
            elif "topic" in key:
                result["topics"] = [t.strip() for t in value.split(',')][:4]
    
    return result

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("## 🛡️ **AI Social Tracker**")
    st.markdown("---")

    if client:
        try:
            db = client[DB_NAME]
            total = db.trends.count_documents({})
            st.metric("📊 Total Posts", total)

            sentiments = {"Positive": 0, "Negative": 0, "Neutral": 0}
            for t in db.trends.find():
                s = t.get("sentiment", "Neutral")
                if s in sentiments:
                    sentiments[s] += 1

            if sum(sentiments.values()) > 0:
                st.markdown("### 🎭 Sentiment Split")
                for s, c in sentiments.items():
                    pct = (c/sum(sentiments.values()))*100
                    emoji = "🟢" if s == "Positive" else "🔴" if s == "Negative" else "⚪"
                    st.progress(pct/100, text=f"{emoji} {s}: {pct:.0f}%")
        except:
            st.write("Loading stats...")
    else:
        st.error("⚠️ MongoDB Disconnected")

    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.info("Try: #RadhaKrishna, #Jungkook, #AI, #TechNews")

    st.markdown("---")
    st.markdown("### 📖 **About**")
    st.markdown("""
    This app uses AI to analyze social media posts and provide insights on sentiment, trends, and engagement potential.

    **Features:**
    - Real-time AI analysis
    - Sentiment detection
    - Hashtag suggestions
    - Trend scoring
    - Cloud storage
    """)

# --- MAIN CONTENT ---
st.markdown("# 🛡️ Hybrid AI Social Tracker")
st.markdown("### *Advanced AI Analysis + Cloud Database*")

st.markdown("""
<div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f64f59 100%); border-radius: 20px; padding: 30px; text-align: center; margin-bottom: 30px;">
    <h2 style="color: white; margin: 0;">🚀 Powered by Llama 3.2 AI</h2>
    <p style="color: rgba(255,255,255,0.9); margin: 10px 0 0 0;">Real-time sentiment, trend & hashtag analysis</p>
</div>
""", unsafe_allow_html=True)

# Input Section
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown("### 📝 **Analyze Your Post**")
    post_text = st.text_area(
        "Enter social media content:",
        placeholder="✍️ Type or paste your post here...\n\nTry: 'Just watched Jungkook's new music video #Jungkook #Butter #BTS is amazing! 🎵'",
        height=120,
        label_visibility="collapsed"
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_btn = st.button("🔍 Analyze", use_container_width=True)

# Results
if analyze_btn and post_text.strip():
    with st.spinner("🧠 AI is analyzing your post..."):
        analysis_result = analyze_post(post_text)
        parsed = parse_analysis(analysis_result)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if client and analysis_result:
            db = client[DB_NAME]
            db.trends.insert_one({
                "text": post_text,
                "analysis": analysis_result,
                "sentiment": parsed["sentiment"],
                "emotion": parsed["emotion"],
                "category": parsed["category"],
                "audience": parsed["audience"],
                "hashtags": parsed["hashtags"],
                "engagement": parsed["engagement"],
                "trend_score": parsed["trend_score"],
                "virality": parsed["virality"],
                "topics": parsed["topics"],
                "timestamp": timestamp
            })
        
        if analysis_result:
            st.markdown("---")
            st.markdown("### 📊 **Analysis Results**")
            
            m1, m2, m3, m4 = st.columns(4)
            
            with m1:
                s = parsed["sentiment"]
                color = "#4ade80" if s == "Positive" else "#f87171" if s == "Negative" else "#94a3b8"
                st.markdown(f"<div class='insight-card' style='text-align:center'><h4 style='margin:0;color:#aaa'>Sentiment</h4><h2 style='margin:10px 0;color:{color}'>{s}</h2></div>", unsafe_allow_html=True)
            
            with m2:
                e = parsed["emotion"]
                st.markdown(f"<div class='insight-card' style='text-align:center'><h4 style='margin:0;color:#aaa'>Emotion</h4><h2 style='margin:10px 0'>{e}</h2></div>", unsafe_allow_html=True)
            
            with m3:
                c = parsed["category"]
                st.markdown(f"<div class='insight-card' style='text-align:center'><h4 style='margin:0;color:#aaa'>Category</h4><h2 style='margin:10px 0'>{c}</h2></div>", unsafe_allow_html=True)
            
            with m4:
                a = parsed["audience"]
                st.markdown(f"<div class='insight-card' style='text-align:center'><h4 style='margin:0;color:#aaa'>Audience</h4><h2 style='margin:10px 0'>{a}</h2></div>", unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            h1, h2 = st.columns([2, 1])
            
            with h1:
                st.markdown("#### 🏷️ **Hashtags**")
                if parsed["hashtags"]:
                    for tag in parsed["hashtags"]:
                        st.markdown(f"<span class='hashtag'>#{tag}</span>", unsafe_allow_html=True)
                else:
                    st.info("No hashtags detected")
            
            with h2:
                st.markdown("#### 📈 **Engagement**")
                eng = parsed["engagement"]
                eng_color = "#4ade80" if eng == "High" else "#fbbf24" if eng == "Medium" else "#94a3b8"
                st.markdown(f"<div style='text-align:center'><span style='font-size:40px;'>🔥</span><h3 style='color:{eng_color}'>{eng}</h3></div>", unsafe_allow_html=True)
            
            t1, t2 = st.columns(2)
            
            with t1:
                st.markdown("#### 🎯 **Trend Score**")
                score = parsed["trend_score"]
                st.progress(score/10, text=f"{score}/10")
                if score >= 7:
                    st.success("🔥 Trending Topic!")
                elif score >= 4:
                    st.info("📊 Moderate Interest")
                else:
                    st.warning("📉 Low Trend")
            
            with t2:
                st.markdown("#### ⚡ **Virality Potential**")
                viral = parsed["virality"]
                if viral.lower() == "yes":
                    st.markdown("### 🚀 YES!")
                    st.success("This post has high viral potential!")
                else:
                    st.markdown("### ❄️ No")
                    st.info("Consider adding more engaging content")
            
            if parsed["topics"]:
                st.markdown("#### 🎯 **Key Topics**")
                topics_str = " | ".join(parsed["topics"])
                st.markdown(topics_str)
            
            with st.expander("🤖 View Full AI Response"):
                st.code(analysis_result)
            
            st.success("✅ Analysis Complete & Saved to Cloud!")

elif analyze_btn and not post_text.strip():
    st.warning("Please enter some text first!")

# --- RECENT INSIGHTS ---
st.markdown("---")
st.markdown("### 📈 **Recent Analyses**")

if client:
    try:
        db = client[DB_NAME]
        trends = list(db.trends.find().sort("timestamp", -1).limit(5))
        
        if trends:
            for trend in trends:
                s = trend.get("sentiment", "Neutral")
                emoji = "🟢" if s == "Positive" else "🔴" if s == "Negative" else "⚪"
                
                with st.expander(f"{emoji} {trend['text'][:60]}... | {trend.get('category', 'Other')}"):
                    c1, c2, c3 = st.columns(3)
                    with c1:
                        st.metric("Sentiment", s)
                    with c2:
                        st.metric("Category", trend.get("category", "N/A"))
                    with c3:
                        st.metric("Trend Score", trend.get("trend_score", "N/A"))
                    
                    if trend.get("hashtags"):
                        tags_str = " ".join([f"#{t}" for t in trend["hashtags"]])
                        st.write("🏷️", tags_str)
                    
                    st.caption(f"🕐 {trend.get('timestamp', 'N/A')}")
        else:
            st.info("🎉 No posts analyzed yet. Be the first to analyze a post above!")
    except Exception as e:
        st.error(f"Error loading trends: {e}")
else:
    st.warning("MongoDB not connected")

st.markdown("---")
st.markdown("<div style='text-align:center;color:#666'>🛡️ Hybrid AI Tracker | Powered by Llama 3.2 + MongoDB Atlas</div>", unsafe_allow_html=True)
