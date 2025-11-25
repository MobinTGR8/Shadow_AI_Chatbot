# Shadow AI Intelligence Platform - Instructions

## 1. Project Overview

The **Shadow AI Intelligence Platform** is an enterprise-grade solution for managing the risks and opportunities associated with "Shadow AI" - the unauthorized use of AI tools by employees. The platform provides a comprehensive suite of tools for risk analysis, compliance monitoring, and governance of AI usage within an organization.

This Streamlit-based application offers an interactive dashboard that allows executives, IT managers, and compliance officers to:

-   **Predict AI-related risks**: Analyze organizational data to predict and quantify potential risks from unauthorized AI usage.
-   **Analyze regulatory compliance**: Scan for compliance with major regulations like GDPR, HIPAA, and CCPA.
-   **Detect Shadow AI**: Identify unauthorized AI tools and services being used within the corporate network.
-   **Recommend AI governance frameworks**: Generate customized AI governance policies and frameworks based on the organization's risk tolerance and industry.
-   **Interact with an AI assistant**: A chatbot that provides guidance on Shadow AI, its risks, and best practices for management.

## 2. How It Works

The platform is built on a modular architecture, with a core set of AI models and services that power the interactive dashboard. Here's a breakdown of the key components:

### 2.1. AI Models

-   `ai_risk_predictor.py`: This model uses a `RandomForestRegressor` to predict an organization's overall risk score based on various factors like the number of AI tools in use, employee adoption rates, data sensitivity, and security controls. The risk prediction is currently simulated, but it's designed to be replaced with a pre-trained model.
-   `ai_compliance_analyzer.py`: This module is responsible for analyzing an organization's compliance with various regulations. It's currently a placeholder and would need to be implemented with a proper compliance scanning engine.
-   `shadow_ai_detector.py`: This component detects unauthorized AI tools. The current implementation is a placeholder and would need to be integrated with network monitoring and endpoint security tools.
-   `ai_governance_recommender.py`: This model generates AI governance frameworks. It's currently a placeholder and would need to be implemented with a knowledge base of governance best practices and regulatory requirements.
-   `chatbot.py`: An enhanced AI chatbot that uses a TF-IDF vectorizer and a pre-trained sentiment analysis model (`distilbert-base-uncased-finetuned-sst-2-english`) to provide intelligent conversation about Shadow AI. The chatbot is powered by a `ShadowAIKnowledgeBase` and uses cosine similarity to find the most relevant answers to user queries.

### 2.2. Services

-   `analytics_dashboard.py`: This service provides the data and logic for the analytics dashboard, including key metrics and visualizations.
-   `database.py`: A placeholder for database interactions. A real implementation would require a database to store organizational data, risk assessments, and compliance reports.
-   `risk_calculator.py`: This module likely contains helper functions for risk calculations, although it is not explicitly used in the current version of the code.
-   `security_manager.py`: A placeholder for security-related functions, such as user authentication and authorization.
-   `voice_handler.py`: A placeholder for voice input and output capabilities, which are not yet implemented.

### 2.3. Data

The platform uses a `ShadowAIKnowledgeBase` (`src/utils/knowledge_base.py`) to power the chatbot. This knowledge base is a JSON file that contains a structured set of questions and answers about Shadow AI risks, opportunities, and governance.

The platform does not currently use any other pre-trained models or datasets. The `ai_risk_predictor` is designed to work with a pre-trained model, but it currently uses a simulated model for demonstration purposes.

## 3. Technologies Used

-   **Core Platform**:
    -   `streamlit`: For building the interactive web application.
    -   `pandas`, `numpy`: For data manipulation and analysis.
    -   `matplotlib`, `seaborn`, `plotly`: For data visualization.
-   **AI/ML Dependencies**:
    -   `scikit-learn`: For the `RandomForestRegressor` model in the `ai_risk_predictor`.
    -   `transformers`, `torch`: For the sentiment analysis model in the `chatbot`.
    -   `joblib`: For saving and loading machine learning models.
    -   `tf-keras`: Included for TensorFlow Keras compatibility, though not explicitly used in the current code.
-   **Additional Features**:
    -   `SpeechRecognition`, `pydub`: For potential voice features (not yet implemented).
    -   `requests`: For making HTTP requests to external APIs.
    -   `openpyxl`: For Excel file support.

## 4. How to Run the Project

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Run the Streamlit application**:
    ```bash
    streamlit run main.py
    ```

## 5. Examples

### Example 1: Predicting AI Risk

1.  Open the application in your browser.
2.  In the sidebar, adjust the "Organization Profile" settings to reflect your organization's size, industry, and AI tool usage.
3.  Navigate to the "Risk Predictor" tab.
4.  Click the "Run Risk Analysis" button.
5.  The platform will display an overall risk score, a breakdown of risk by category, and a set of AI-generated recommendations for mitigating the identified risks.

### Example 2: Chatting with the AI Assistant

1.  In the sidebar, click the "AI Assistant" button to open the chat interface.
2.  Ask a question about Shadow AI, such as "What are the risks of using unauthorized AI tools?" or "How can I create a governance framework for AI?".
3.  The chatbot will provide a detailed answer based on its knowledge base.

## 6. What's Next?

This platform is a powerful tool for managing Shadow AI, but there are several areas where it could be improved:

-   **Implement real AI models**: The current risk predictor and other AI models are simulated. Replacing them with pre-trained models would significantly improve the platform's accuracy and utility.
-   **Integrate with external data sources**: Integrating with network monitoring tools, endpoint security solutions, and other data sources would enable the platform to provide a more accurate and comprehensive view of Shadow AI usage.
-   **Add user authentication and authorization**: Implementing a proper security model would allow for granular control over who can access the platform and what they can do.
-   **Implement voice features**: The `voice_handler.py` service suggests that voice features were planned. Implementing these features would make the platform more accessible and user-friendly.
-   **Build out the remaining services**: The `database.py`, `risk_calculator.py`, and `security_manager.py` services are currently placeholders. Building out these services would provide a more robust and feature-rich platform.
