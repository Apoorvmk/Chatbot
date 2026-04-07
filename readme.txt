Project: Internshala AI Chatbot Assistant

Description:
This project is a smart chatbot prototype designed to assist users on an internship platform like Internshala. It helps users with internship search, resume guidance, application tracking, safety awareness, and general platform navigation.

Approach:
The system is built using a hybrid approach combining basic NLP, machine learning, and rule-based logic.

* NLP: Used CountVectorizer to convert text into numerical features
* ML Model: Implemented Multinomial Naive Bayes for intent classification
* UI: Built an interactive chat interface using Streamlit
* State Handling: Managed conversation flow using session memory

The chatbot is designed around real user journeys such as searching internships, applying, tracking applications, and improving resumes. Internshala provides features like a free resume builder and internship search with filters, which are reflected in the chatbot’s responses. ([Internshala][1])

Features:

* Intent detection (internships, resume, applications, safety, help, etc.)
* Internship guidance with filters and application steps
* Resume guidance with redirection to resume builder
* Application tracking assistance
* Scam awareness and safety tips
* Complaint registration with ID tracking
* Context-aware conversation flow
* Interactive chat UI

Design Decision (LLM Consideration):
Instead of integrating a large language model (LLM), a lightweight ML-based approach was used to ensure fast performance, simplicity, and reliability within limited time and resources. The system is structured in a modular way so that open-source LLMs (like LLaMA or Mistral) can be integrated in the future for more advanced conversational capabilities.

Limitations:

* Limited training dataset
* Basic NLP without deep contextual understanding
* No real backend or database integration

Future Improvements:

* Integration with open-source LLMs for advanced responses
* Use of embeddings for semantic understanding
* Database integration for persistent storage
* Real-time API integration with platform services
* Personalized recommendations for users

Conclusion:
This project demonstrates how a scalable AI chatbot system can be designed without relying on external APIs like ChatGPT, while still maintaining a structured, practical, and product-oriented approach.


