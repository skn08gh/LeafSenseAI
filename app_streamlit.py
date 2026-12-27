"""
LeafSense AI - Streamlit deployment wrapper

Keeps the original Gradio app.py unchanged and reuses its existing analysis,
recommendation, chatbot, and history functions. Run with:
    streamlit run app_streamlit.py

Note: the Plant Care Reminders tab is a placeholder because the existing
plantcare_reminders.py builds Gradio-specific UI components.
"""

import streamlit as st
import app as leaf_app  # Reuses existing project logic; does not launch Gradio.

st.set_page_config(
    page_title="LeafSense AI",
    page_icon="🌿",
    layout="wide",
)

st.markdown(
    """
    <div style="text-align:center; padding: 0.6rem 0 1rem;">
      <h1>🌿 LeafSense AI</h1>
      <p>Plant identification • Health analysis • Personalized plant care</p>
    </div>
    """,
    unsafe_allow_html=True,
)

analyzer_tab, recommend_tab, chatbot_tab, reminders_tab, history_tab = st.tabs(
    [
        "🔍 Plant Health Analyzer",
        "🪴 Plant Recommendations",
        "💬 PlantPal",
        "⏰ Care Reminders",
        "📜 History",
    ]
)

# -------------------- Plant Health Analyzer --------------------
with analyzer_tab:
    st.write("Upload a plant photograph to identify it and view initial care guidance.")
    uploaded_image = st.file_uploader(
        "📷 Upload plant image",
        type=["jpg", "jpeg", "png", "webp"],
        key="plant_image",
    )

    if uploaded_image is not None:
        from PIL import Image
        image = Image.open(uploaded_image).convert("RGB")
        st.image(image, caption="Your uploaded plant", use_container_width=True)

        if st.button("🌿 Analyze Plant", type="primary"):
            with st.spinner("Analyzing your plant..."):
                report, plant_key = leaf_app.predict_plant(image)
                st.session_state["analysis_report"] = report
                st.session_state["selected_plant"] = plant_key

    if st.session_state.get("analysis_report"):
        st.markdown(st.session_state["analysis_report"])

    if leaf_app.model is None:
        st.warning(
            "Plant identification model is not loaded. Add the checkpoint file "
            "expected by app.py (plant_species_model.pth), or update MODEL_PATH "
            "to your compressed checkpoint filename."
        )

# -------------------- Environmental Recommendations --------------------
with recommend_tab:
    st.subheader("🌱 Find plants that match your environment")
    col1, col2 = st.columns(2)

    with col1:
        temperature = st.number_input("🌡 Temperature (°C)", min_value=-10.0, max_value=60.0, value=25.0)
        humidity = st.number_input("💧 Humidity (%)", min_value=0.0, max_value=100.0, value=60.0)

    with col2:
        light = st.selectbox("☀️ Light level", ["low", "medium", "bright"], index=1)
        soil_moisture = st.selectbox("🪴 Soil moisture", ["dry", "moderate", "moist"], index=1)

    with st.expander("💡 Light and soil moisture guide"):
        st.markdown(
            """
            **Low light:** darker indoor area with little direct sunlight.  
            **Medium light:** reasonably bright area with indirect or filtered sunlight.  
            **Bright light:** very bright location, sometimes including direct sunlight.

            **Dry:** soil feels dry to the touch.  
            **Moderate:** slightly damp, not wet or soggy.  
            **Moist:** noticeably damp, but not sitting in water.
            """
        )

    if st.button("🌿 Find My Best Plants", type="primary"):
        with st.spinner("Finding suitable plants..."):
            result_html = leaf_app.recommend_plants_ui(
                temperature, light, humidity, soil_moisture
            )
            st.components.v1.html(result_html, height=900, scrolling=True)

# -------------------- PlantPal Chatbot --------------------
with chatbot_tab:
    st.subheader("🌱 PlantPal")
    st.write("Ask about watering, light, yellow leaves, pests, growth, soil, or repotting.")

    plant_options = leaf_app.PLANT_CHOICES
    selected_plant = st.selectbox(
        "🌿 Choose your plant",
        options=[None] + plant_options,
        format_func=lambda x: "Choose a plant..." if x is None else x[0],
        key="plantpal_plant_choice",
    )
    plant_key = selected_plant[1] if selected_plant else st.session_state.get("selected_plant")

    if "plantpal_history" not in st.session_state:
        st.session_state["plantpal_history"] = []

    for message in st.session_state["plantpal_history"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_message = st.chat_input("Message PlantPal...")
    if user_message:
        history, updated_plant, _ = leaf_app.send_message(
            user_message,
            st.session_state["plantpal_history"],
            plant_key,
        )
        st.session_state["plantpal_history"] = history
        st.session_state["selected_plant"] = updated_plant
        st.rerun()

    quick_questions = {
        "🪴 Care Routine": "Make me a personalized care routine.",
        "💧 Watering": "How should I water this plant?",
        "☀️ Light": "How much light does this plant need?",
        "🍂 Yellow Leaves": "My plant has yellow leaves. What should I check?",
        "🐛 Pests": "I think my plant has pests. What should I check?",
        "📈 Growth": "My plant is not growing well. What should I check?",
        "🪴 Repotting": "Should I repot this plant?",
        "🥀 Drooping": "My plant is drooping. What should I check first?",
    }

    button_cols = st.columns(4)
    for i, (label, question) in enumerate(quick_questions.items()):
        if button_cols[i % 4].button(label, key=f"quick_{i}"):
            history, updated_plant, _ = leaf_app.quick_question(
                question,
                st.session_state["plantpal_history"],
                plant_key,
            )
            st.session_state["plantpal_history"] = history
            st.session_state["selected_plant"] = updated_plant
            st.rerun()

# -------------------- Care Reminders --------------------
with reminders_tab:
    st.subheader("⏰ Plant Care Reminders")
    st.info(
        "Your original plantcare_reminders.py creates Gradio UI components. "
        "That feature needs a separate Streamlit conversion to work in this version. "
        "The original Gradio app remains unchanged and still contains its reminder UI."
    )

# -------------------- Analysis History --------------------
with history_tab:
    st.subheader("📜 Previous plant analyses")
    if st.button("🔄 Refresh History"):
        st.session_state["history_data"] = leaf_app.get_history()

    if "history_data" not in st.session_state:
        st.session_state["history_data"] = leaf_app.get_history()

    st.json(st.session_state["history_data"])

st.divider()
st.caption("🌿 LeafSense AI • AI-Based Houseplant Health Analyzer")
st.caption(
    "Health assessment is a preliminary visual screening based on image appearance, "
    "not a definitive plant-disease diagnosis."
)
