# ZenoBot – AI-Powered Telegram Chatbot for Sleep Disorder Prediction

## Project Overview

ZenoBot is an AI-powered Telegram chatbot designed to predict potential sleep disorders using machine learning and interactive health assessments. The chatbot collects health and lifestyle information from users, analyzes their responses, and provides personalized lifestyle recommendations.

The project combines machine learning, chatbot development, software engineering, and quality assurance to demonstrate a practical application of artificial intelligence in healthcare.

## Project Objectives

- Predict potential sleep disorders using machine learning.
- Provide an interactive and user-friendly Telegram chatbot.
- Analyze health and lifestyle factors affecting sleep quality.
- Generate personalized lifestyle recommendations.
- Evaluate machine learning performance and software reliability.

## Key Features

- Interactive Telegram chatbot interface.
- Machine learning-based sleep disorder prediction.
- Health and lifestyle assessment.
- Personalized lifestyle recommendations.
- Data preprocessing and missing value handling.
- Machine learning model comparison.
- Functional testing and software quality assurance.
- Secure Telegram bot token management using environment variables.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data preprocessing and analysis |
| Scikit-learn | Machine learning implementation |
| Telegram Bot API | Chatbot integration |
| Decision Tree | Sleep disorder prediction |
| Random Forest | Model performance comparison |
| K-Nearest Neighbors | Model performance comparison |
| Git and GitHub | Version control and project documentation |

## System Workflow

1. The user starts a conversation with ZenoBot through Telegram.
2. The chatbot collects health and lifestyle information.
3. User responses are processed and prepared for prediction.
4. The trained machine learning model predicts a potential sleep disorder.
5. The chatbot displays the prediction and lifestyle recommendations.

## Machine Learning Features

The prediction model considers the following input features:

- Age
- Sleep duration
- Quality of sleep
- BMI category
- Systolic blood pressure
- Diastolic blood pressure
- Heart rate
- Daily steps

## Machine Learning Performance

The following results were reported during the academic project evaluation:

| Machine Learning Model | Recall | F1-Score |
|---|---:|---:|
| Decision Tree | 82.56% | 82.96% |
| Random Forest | 82.56% | 82.96% |
| K-Nearest Neighbors | 81.78% | 81.70% |

The Decision Tree classifier was implemented in the Telegram chatbot for sleep disorder prediction.

## Software Testing and Quality Assurance

The application was evaluated through software testing to assess functionality, reliability, and compliance with defined acceptance criteria.

| Testing Metric | Result |
|---|---:|
| Total Test Cases | 62 |
| Passed Test Cases | 58 |
| Failed Test Cases | 4 |
| Test Pass Rate | 93.55% |

These results represent the original academic project evaluation and have not been independently reproduced for this repository version.

## Dataset

The project uses the Sleep Health and Lifestyle Dataset, which contains health and lifestyle attributes associated with sleep quality and sleep disorders.

Dataset Source: [Kaggle – Sleep Health and Lifestyle Dataset](https://www.kaggle.com/datasets/eunosmario/sleep-health-and-lifestyle-dataset)

The dataset is not included in this repository because redistribution permissions have not yet been verified.

Download the appropriate dataset, ensure its columns match the application requirements, and save it as `backenddata.csv` in the project directory.

## Project Structure

    ZenoBot/
    ├── Main_bot.py
    ├── ML_Models_Testing.py
    ├── requirements.txt
    ├── ZenoBot_Project_Report.pdf
    ├── README.md
    └── .gitignore

The dataset file `backenddata.csv` must be added locally before running the chatbot.

## Installation and Setup

### 1. Clone the Repository

    git clone https://github.com/priyankamore02/ZenoBot-AI-Powered-Telegram-Chatbot-for-Sleep-Disorder-Prediction.git

### 2. Navigate to the Project Directory

    cd ZenoBot-AI-Powered-Telegram-Chatbot-for-Sleep-Disorder-Prediction

### 3. Install Required Libraries

    pip install -r requirements.txt

### 4. Prepare the Dataset

Place the required `backenddata.csv` file in the project directory.

### 5. Configure the Telegram Bot Token

Create a Telegram bot using BotFather and configure the token as an environment variable.

For Windows Command Prompt:

    set TELEGRAM_BOT_TOKEN=your_bot_token

For macOS or Linux:

    export TELEGRAM_BOT_TOKEN="your_bot_token"

Never share or commit your actual Telegram bot token.

### 6. Run the Chatbot

    python Main_bot.py

### 7. Evaluate Machine Learning Models

    python ML_Models_Testing.py

## Project Documentation

The detailed project report includes system architecture, functional and nonfunctional requirements, implementation details, machine learning results, chatbot demonstrations, and software testing documentation.

[View ZenoBot Project Report](ZenoBot_Project_Report.pdf)

## Individual Contributions

**Priyanka Sharadchandra More**

- System architecture and backend development.
- Machine learning and chatbot implementation.
- Functional and nonfunctional requirements.
- Test planning and acceptance criteria.
- Test case development and execution.
- Defect management and quality assurance.
- Technical documentation and project presentation.

Originally developed as a collaborative academic project at the University of Louisville. This repository showcases my personal technical contributions.

## Future Enhancements

- Improve prediction performance using additional training data.
- Expand chatbot functionality and user interaction.
- Implement automated software testing.
- Deploy the chatbot using cloud infrastructure.
- Improve data privacy and security mechanisms.

## Disclaimer

ZenoBot is an academic machine learning prototype developed for educational and research purposes. It is not a medical diagnostic tool and should not be used as a substitute for professional medical advice, diagnosis, or treatment.

## Author

**Priyanka Sharadchandra More**

Master of Science in Computer Science

University of Louisville

[GitHub Profile](https://github.com/priyankamore02)
