import streamlit as st 
import joblib

model = joblib.load(
    "models/ids_model.pkl"
)

protocol_encoder = joblib.load(
    "models/protocol_encoder.pkl"
)

service_encoder = joblib.load(
    "models/service_encoder.pkl"
)

flag_encoder = joblib.load(
    "models/flag_encoder.pkl"
)

st.set_page_config(
    page_title="AI Intrusion Detection System",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ AI-Based Intrusion Detection System")

st.markdown(
    "Machine Learning-Based Network Intrusion Detection"
)

st.sidebar.title("Project Information")

st.sidebar.write(
    "Algorithm: Random Forest"
)

st.sidebar.write(
    "Dataset: NSL-KDD"
)

st.sidebar.write(
    "Accuracy: 99.86%"
)

st.subheader("Network Traffic Parameters")

duration = st.number_input(
    "Duration",
    min_value=0
)

protocol = st.selectbox(
    "Protocol",
    protocol_encoder.classes_
)

service = st.selectbox(
    "Service",
    service_encoder.classes_
)

flag = st.selectbox(
    "Flag",
    flag_encoder.classes_
)

src_bytes = st.number_input(
    "Source Bytes",
    min_value=0
)

dst_bytes = st.number_input(
    "Destination Bytes",
    min_value=0
)

if st.button("Detect Attack"):
    
    protocol_value = protocol_encoder.transform([protocol])[0]
    service_value = service_encoder.transform([service])[0]
    flag_value = flag_encoder.transform([flag])[0]
    
    sample = [[
        duration,
        protocol_value,
        service_value,
        flag_value,
        src_bytes,
        dst_bytes
    ]]

    prediction = model.predict(
        sample
    )

    if prediction[0] == 1:
        st.success(
            "Normal Traffic"
        )
    else:
        st.error(
            "Attack Detected"
        )
