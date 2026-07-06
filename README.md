# ✈️ SkyInsight AI — Explainable BI Dashboard

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CatBoost](https://img.shields.io/badge/CatBoost-F3D211?style=for-the-badge&logo=catboost&logoColor=black)
![SHAP](https://img.shields.io/badge/SHAP-Explainable%20AI-059669?style=for-the-badge)

**Live Demo:** [https://skyinsight-ai.streamlit.app/](https://skyinsight-ai.streamlit.app/)

SkyInsight AI is an advanced Business Intelligence and Explainable AI (XAI) dashboard designed to analyze and predict airline passenger satisfaction. It leverages a state-of-the-art CatBoost classification model and SHAP (SHapley Additive exPlanations) to not only predict satisfaction but also thoroughly explain *why* predictions are made, generating actionable strategic recommendations.

## 🌟 Key Features

1. **📊 Dashboard Overview**
   - High-level executive summary of passenger satisfaction metrics.
   - Dynamic service quality radar and KPI trackers.

2. **📈 Business Intelligence Analytics**
   - Deep dive into passenger demographics, service dimensions, and delay impacts.
   - Interactive Plotly visualizations exploring how class and travel types affect outcomes.

3. **🤖 ML Prediction Center**
   - Live prediction engine achieving **96.47% accuracy**.
   - Input custom passenger data (demographics, service ratings, delays) to instantly predict satisfaction and visualize prediction confidence.

4. **🧠 AI Explainability Assistant**
   - Built-in interactive chatbot powered by SHAP values.
   - Understand the model's inner workings by asking questions like "What are the most important features?" or "How do delays impact predictions?"

5. **🎯 Strategic Recommendations**
   - Data-driven action plans translated directly from ML insights.
   - Prioritized operational recommendations backed by quantitative SHAP evidence to maximize ROI on passenger experience.

## 🚀 Technologies Used
* **Frontend:** Streamlit, Vanilla CSS (Premium Glassmorphism Design)
* **Visualizations:** Plotly Express & Plotly Graph Objects
* **Machine Learning:** CatBoost Classifier
* **Model Explainability:** SHAP
* **Data Processing:** Pandas, NumPy

## 💻 Running Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/Yogesh-DataScientist/SkyInsight-AI.git
   cd SkyInsight-AI
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Launch the Streamlit application:
   ```bash
   streamlit run app.py
   ```

## 📂 Project Structure
* `app.py`: Main Streamlit application and UI components.
* `catboost_model.pkl`: Pre-trained CatBoost classifier.
* `train.csv`: Airline Passenger Satisfaction dataset.
* `requirements.txt`: Python dependencies.

---
*Built with ❤️ for data-driven aviation intelligence.*
