import streamlit as st
import requests

st.title("RAG Tutor Chat & Quiz UI")

prompt = st.text_area("Enter your ML-related question:", height=150)

if st.button("Get Explanation"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Generating explanation..."):
            response = requests.post(
                "http://localhost:9000/generate",
                json={"prompt": prompt},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            if response.status_code == 200:
                explanation = response.json().get("generated_text", "")
                if explanation:
                    st.markdown("### Explanation:")
                    st.write(explanation)
                else:
                    st.error("No explanation received.")
            else:
                st.error(f"API error: {response.status_code}")

if st.button("Generate Quiz"):
    if not prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        with st.spinner("Generating quiz..."):
            # Step 1: Get explanation first
            explanation_response = requests.post(
                "http://localhost:9000/generate",
                json={"prompt": prompt},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            explanation = explanation_response.json().get("generated_text", "")
            if not explanation:
                st.error("No explanation received; cannot generate quiz.")
            else:
                # Step 2: Generate quiz based on explanation
                quiz_prompt = f"""
                Based on the following explanation, generate 3 multiple-choice quiz questions with 4 options each and indicate the correct answer:

                Explanation:
                {explanation}
                """
                quiz_response = requests.post(
                    "http://localhost:9000/generate",
                    json={"prompt": quiz_prompt},
                    headers={"Content-Type": "application/json"},
                    timeout=30
                )
                quiz_text = quiz_response.json().get("generated_text", "")
                if quiz_text:
                    st.markdown("### Quiz:")
                    st.write(quiz_text)
                else:
                    st.error("No quiz generated.")
