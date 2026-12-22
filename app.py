import streamlit as st
import pickle

with open("scamshield_model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️"
)

st.title("🛡️ ScamShield AI")
st.subheader("AI-Based Suspicious Message Detection")

st.write("Check whether a message looks suspicious or safe.")

message = st.text_area("Enter your message:")

if st.button("Check Message"):

    if message.strip():

        prediction = model.predict([message])[0]
        st.write("Debug Prediction:", prediction)
        if prediction == "Scam":
            st.error("⚠️ Warning! This message may be a SCAM!")

        else:
            st.success("✅ This message appears SAFE.")

    else:
        st.warning("Please enter a message.")