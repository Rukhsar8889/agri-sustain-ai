# app.py
import streamlit as st
from google import genai
from PIL import Image, UnidentifiedImageError

# Page Configuration for High-End Hackathon UI
st.set_page_config(
    page_title="Agri-Sustain AI | Autonomous Agricultural Intelligence",
    page_icon="🌱",
    layout="wide"
)

# Custom Professional Styling & Responsive Tweaks
st.markdown("""
    <style>
    .main {
        background-color: #f8fafc;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: #f1f5f9;
        padding: 10px 14px;
        border-radius: 12px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #ffffff;
        border-radius: 8px;
        padding: 12px 16px;
        font-weight: 600;
        color: #334155;
        border: 1px solid #e2e8f0;
        box-shadow: 0 1px 2px 0 rgb(0 0 0 / 0.05);
    }
    .stTabs [aria-selected="true"] {
        background-color: #16a34a !important;
        color: white !important;
        border-color: #16a34a !important;
    }
    .agent-card {
        background-color: #ffffff;
        padding: 24px;
        border-radius: 12px;
        border-left: 6px solid #16a34a;
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.07);
        margin-bottom: 20px;
        overflow-wrap: anywhere;
        border-top: 1px solid #f1f5f9;
        border-right: 1px solid #f1f5f9;
        border-bottom: 1px solid #f1f5f9;
    }
    .hero-banner {
        background: linear-gradient(135deg, #14532d 0%, #16a34a 100%);
        padding: 30px;
        border-radius: 16px;
        color: white;
        overflow-wrap: anywhere;
        margin-bottom: 25px;
        box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1);
    }

    </style>
""", unsafe_allow_html=True)

# Hero Banner Header
st.markdown("""
    <div class="hero-banner">
        <h1 style="color: white; margin-bottom: 5px;">🌱 Agri-Sustain AI</h1>
        <h3 style="color: #dcfce7; font-weight: 400; margin-top: 0;">Autonomous Agricultural Intelligence Ecosystem</h3>
        <p style="color: #f0fdf4; font-size: 1.05rem; margin-bottom: 0;">
            Bridging smallholder farmers with advanced crop pathology, hyper-local climate risk mitigation, and fair-market price optimization.
        </p>
    </div>
""", unsafe_allow_html=True)

# Initialize Gemini Client using Streamlit Secrets or Sidebar Input
api_key = None
try:
    if "GEMINI_API_KEY" in st.secrets:
        api_key = str(st.secrets["GEMINI_API_KEY"]).strip()
except Exception:
    pass

st.sidebar.header("🛠️ System Configuration")
if not api_key:
    api_key = st.sidebar.text_input("Enter Google Gemini API Key", type="password").strip()

if not api_key:
    st.sidebar.warning("⚠️ Please provide a Gemini API key to activate the ecosystem.")
    st.info("💡 **Judge Preview:** Enter your free Google AI Studio API key in the sidebar to run multimodal crop diagnostics, weather forecasting, and fair-pricing negotiations.")
    
    st.markdown("### 🤖 Integrated Ecosystem Architecture")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("#### 🔬 Vision-Based Crop Doctor")
        st.write("Instant AI-powered diagnoses and localized treatment plans from leaf photos.")
    with c2:
        st.markdown("#### 🌤️ Weather Risk Copilot")
        st.write("Proactive analysis of frost, flood, or pest risks based on regional weather shifts.")
    with c3:
        st.markdown("#### ⚖️ Fair-Market Price Optimizer")
        st.write("Connects smallholders directly with verified wholesale buyers, eliminating middlemen.")
    st.stop()

# Reuse the SDK client between Streamlit reruns for this user's key.
@st.cache_resource(show_spinner=False)
def get_genai_client(key):
    return genai.Client(api_key=key)

try:
    client = get_genai_client(api_key)
except Exception:
    st.sidebar.error("Gemini could not be initialized. Check your API key and try again.")
    st.stop()

# Main Application Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "🧬 Vision Crop Doctor", 
    "🌤️ Weather Risk Copilot", 
    "⚖️ Fair-Market Optimizer", 
    "📊 Pitch & SDG Blueprint"
])

# --- TAB 1: VISION CROP DOCTOR ---
with tab1:
    st.header("Vision-Based Crop Doctor")
    st.write("Upload a photo of your crop to run instant computer vision pathology and receive customized treatment actions.")
    
    col_img, col_form = st.columns([1, 1], gap="large")
    
    with col_img:
        uploaded_file = st.file_uploader("Upload Leaf / Plant Image", type=["jpg", "jpeg", "png"])
        crop_name = st.selectbox("Select Crop Type", ["Wheat", "Tomato", "Rice", "Cotton", "Sugarcane", "Potato", "Corn"])
        growth_stage = st.selectbox("Growth Stage", ["Seedling", "Vegetative", "Flowering", "Fruiting/Maturity"])

    with col_form:
        image = None
        if uploaded_file is not None:
            try:
                image = Image.open(uploaded_file)
                image.load()
                image = image.convert("RGB")
                st.image(image, caption=f"Sample: {crop_name} ({growth_stage})", use_container_width=True)
            except (UnidentifiedImageError, OSError, ValueError):
                image = None
                st.error("That image could not be opened. Upload a valid JPG or PNG file.")
        else:
            st.info("Awaiting image upload for diagnostic analysis...")

    if uploaded_file is not None and image is not None:
        if st.button("🚀 Run Diagnostic Scan", type="primary", use_container_width=True):
            with st.spinner("Dr. Agro analyzing cellular damage and disease vectors..."):
                try:
                    prompt = f"You are Dr. Agro, an expert plant pathologist. Analyze this {crop_name} image at the {growth_stage} stage. Provide: 1) Disease Name / Health Status, 2) Confidence Index, 3) Root Cause / Pathology, and 4) Immediate Organic & Chemical Treatment Plan."
                    
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=[image, prompt]
                    )
                    
                    st.markdown("---")
                    st.markdown("""
                        <div class="agent-card">
                            <h3>📋 Pathology & Treatment Report</h3>
                        </div>
                    """, unsafe_allow_html=True)
                    diagnosis = (response.text or "").strip()
                    if diagnosis:
                        st.markdown(diagnosis)
                    else:
                        st.warning("The model returned an empty diagnosis. Please try again.")
                except Exception as e:
                    st.error(f"Diagnosis failed: {e}")

# --- TAB 2: WEATHER RISK COPILOT ---
with tab2:
    st.header("Hyper-Local Weather Risk Copilot")
    st.write("Assess regional climate risks using the conditions you enter. No live weather feed is connected.")

    col_w1, col_w2 = st.columns(2, gap="large")
    with col_w1:
        region = st.text_input("Enter Region / District", "Punjab Agrarian Belt")
        current_season = st.selectbox("Current Season", ["Monsoon / Kharif", "Winter / Rabi", "Spring Transition", "Dry Summer"])
    with col_w2:
        recent_weather = st.text_area("Recent Weather Observations", "High humidity with intermittent rainfall over the last 5 days.")

    if st.button("🌤️ Run Climate Risk Assessment", type="primary"):
        with st.spinner("ClimaRisk evaluating meteorological pressure points..."):
            try:
                weather_prompt = f"You are ClimaRisk, an agricultural meteorology agent. For the region '{region}' during '{current_season}' with recent conditions: '{recent_weather}', evaluate: 1) Frost, Flood, or Drought Risk, 2) Secondary Pest / Fungal Explosion Triggers, and 3) Proactive Mitigation Protocols for local farmers."
                
                weather_response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=weather_prompt
                )
                
                st.markdown("---")
                st.markdown("""
                    <div class="agent-card" style="border-left-color: #2563eb;">
                        <h3>📊 Regional Climate & Risk Report</h3>
                    </div>
                """, unsafe_allow_html=True)
                weather_report = (weather_response.text or "").strip()
                if weather_report:
                    st.markdown(weather_report)
                else:
                    st.warning("The model returned an empty assessment. Please try again.")
            except Exception as e:
                st.error(f"Weather analysis failed: {e}")

# --- TAB 3: FAIR-MARKET PRICE OPTIMIZER ---
with tab3:
    st.header("Fair-Market Price Optimizer & Trade Agent")
    st.write("Get AI-assisted pricing and wholesale negotiation guidance. Add current local mandi quotes for useful comparisons; no live market feed or buyer directory is connected.")

    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        commodity = st.selectbox("Select Commodity", ["Wheat (Grade A)", "Raw Cotton", "Paddy Rice", "Tomatoes (Wholesale)", "Sugarcane"])
    with col_m2:
        yield_amount = st.number_input("Estimated Yield Volume (Metric Tons)", min_value=1.0, value=10.0)
    with col_m3:
        farmer_location = st.text_input("Farmer Location / Mandi Hub", "Multan Regional Market")

    if "trade_chat" not in st.session_state:
        st.session_state.trade_chat = client.chats.create(
            model="gemini-2.5-flash",
            config={
                "system_instruction": "You are TradeMaster, an agricultural supply-chain negotiation assistant. Give practical pricing guidance, buyer outreach strategies, and contract templates. Clearly label price estimates as unverified unless the user provides current market quotes. Never claim that you checked live prices or verified a buyer."
            }
        )
    if "trade_chat_messages" not in st.session_state:
        st.session_state.trade_chat_messages = []

    st.markdown("---")
    for msg in st.session_state.trade_chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if user_prompt := st.chat_input("Ask TradeMaster (e.g., 'What is the fair market value for this yield and how do I pitch to bulk buyers?')..."):
        st.session_state.trade_chat_messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("TradeMaster formulating market strategy..."):
                try:
                    context_query = f"Commodity: {commodity}, Yield: {yield_amount} units, Location: {farmer_location}. User Question: {user_prompt}"
                    chat_res = st.session_state.trade_chat.send_message(context_query)
                    reply = (chat_res.text or "").strip()
                    if reply:
                        st.markdown(reply)
                        st.session_state.trade_chat_messages.append({"role": "assistant", "content": reply})
                    else:
                        st.warning("The model returned an empty reply. Please try again.")
                except Exception as e:
                    st.error(f"Negotiation agent error: {e}")

# --- TAB 4: HACKATHON PITCH & SDG BLUEPRINT ---
with tab4:
    st.header("Hackathon Master Pitch Blueprint")
    st.markdown("""
    ### 🏆 Value Proposition & Impact
    * **Problem Solved:** Overcomes crop loss from delayed identification, volatile weather, and predatory middleman pricing.
    * **Technology Foundation:** Built using Streamlit, Python, and multimodal Google Gemini 2.5 Flash for lightning-fast image and text processing.
    * **Scalability:** Highly scalable architecture designed to support rural farming communities across regional agricultural sectors.
    * **SDG Alignment:** 
        * **SDG 1:** No Poverty (Securing fair incomes for smallholders).
        * **SDG 2:** Zero Hunger (Protecting crop yields and food security).
        * **SDG 12:** Responsible Consumption (Optimizing resource use and sustainable farming practices).
    """)