import joblib
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import os

# ===============================
# SECTION 1: Pre-trained Marks Predictor
# ===============================
st.title("📚 Welcome to My Marks Predictor")

MODEL_PATH = "marksprediction.model"

if os.path.exists(MODEL_PATH):
    maark_model = joblib.load(MODEL_PATH)

    def marks_predict(hrs):
        marks_prediction = maark_model.predict([[int(hrs)]])
        st.success(f"🎯 Predicted Marks: {marks_prediction[0]} / 100")

    hrs = st.text_input("⏳ Enter your study hours:")
    if hrs:
        marks_predict(hrs)
else:
    st.warning("⚠️ Pre-trained model not found! Please upload one in the Train New Model section.")

# ===============================
# SECTION 2: Train New Model from CSV
# ===============================
st.divider()
st.header("🧠 Train Your Own Model from CSV")
uploaded_file = st.file_uploader("📂 Upload a CSV file", type=["csv"])

if uploaded_file:
    try:
        df = pd.read_csv(uploaded_file)
        st.write("🔍 Preview of Uploaded Data:")
        st.dataframe(df.head())

        columns = df.columns.tolist()
        target_col = st.selectbox("🎯 Select Target Column", columns)
        feature_cols = st.multiselect("🧮 Select Feature Columns", [c for c in columns if c != target_col])

        if target_col and feature_cols:
            if st.button("🚀 Train Model"):
                X = df[feature_cols]
                y = df[target_col]

                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                model = LinearRegression()
                model.fit(X_train, y_train)

                score = model.score(X_test, y_test)
                st.success(f"✅ Model trained with {round(score*100, 2)}% accuracy (R² Score)")

                # Save the new model
                joblib.dump(model, "marksprediction.model")
                st.info("💾 Model saved as 'marksprediction.model'. It will be used for predictions above.")

                # Visualization
                y_pred = model.predict(X_test)
                fig, ax = plt.subplots()
                ax.scatter(y_test, y_pred)
                ax.set_xlabel("Actual")
                ax.set_ylabel("Predicted")
                ax.set_title("📊 Actual vs Predicted")
                st.pyplot(fig)

                st.subheader("🔮 Make Predictions")
                input_data = {}
                for col in feature_cols:
                    val = st.number_input(f"Enter value for {col}", value=0.0)
                    input_data[col] = val

                if st.button("📈 Predict Output"):
                    input_df = pd.DataFrame([input_data])
                    prediction = model.predict(input_df)[0]
                    st.metric(label="📌 Predicted Result", value=round(prediction, 2))
    except Exception as e:
        st.error(f"⚠️ Error processing file: {e}")
