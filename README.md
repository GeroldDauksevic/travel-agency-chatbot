
# TravelGo — Travel Agency FAQ Chatbot

## Project Information

- Author: Gerold Dauksevic
- Group: DIEFU24
- Course: Natural Language Processing
- Topic: Travel Agency Chatbot
- Method: Rule-based system (if-else in Python)
- Version: 1.0

## Project Description

TravelGo is a simple rule-based FAQ chatbot for a
fictional travel agency. The chatbot processes user
questions, identifies their intent using predefined
rules and retrieves corresponding answers from
a JSON knowledge base.

The application uses Streamlit to provide a web
interface.

## Features

- Travel booking information
- Booking cancellation
- Payment methods
- Travel insurance information
- Baggage information
- Text preprocessing
- Rule-based intent recognition
- Fallback responses
- Chat history
- Frequently asked question buttons

## System Architecture

User input
    -> Text preprocessing
    -> Intent recognition
    -> JSON knowledge base
    -> Chatbot response

The system does not use machine learning or
generative language models.

## Project Files

| File | Description |
|---|---|
| app.py | Streamlit web interface |
| chatbot.py | Chatbot logic |
| faq.json | Knowledge base |
| requirements.txt | Python dependencies |
| prepare_benchmark.py | Benchmark preparation |
| run_benchmark.py | Automated testing |
| analyze_benchmark.py | Error analysis |
| benchmark_version.txt | SHA-256 file checksums |
| TravelGo_Benchmark.xlsx | Prepared test questions |
| TravelGo_Benchmark_Results.xlsx | Benchmark results |
| TravelGo_Benchmark_Analyzed.xlsx | Detailed error analysis |

## Installation

Python 3.12 is recommended.

Create a virtual environment:

    python3 -m venv .venv

Activate it on macOS or Linux:

    source .venv/bin/activate

Activate it on Windows:

    .venv\Scripts\activate

Install the required libraries:

    python -m pip install -r requirements.txt

## Running the Chatbot

Start the application:

    python -m streamlit run app.py

Open the following address in a web browser:

    http://localhost:8501

## Example Questions

- How can I book a trip?
- Can I cancel my booking?
- What payment methods do you accept?
- Is travel insurance included?
- What is the baggage allowance?

## Dataset

The dataset was created specifically for this project.

It contains five FAQ categories and a fallback
response. All information describes a fictional
travel agency. No personal customer data is used.

## Benchmark

The chatbot was evaluated using 20 questions:

- 5 direct questions
- 5 paraphrased questions
- 5 noisy questions
- 5 unanswerable questions

Expected answers were prepared before testing.

Run the benchmark using:

    python run_benchmark.py

Run the error analysis using:

    python analyze_benchmark.py

To regenerate the initial benchmark, place the
original course template FAQ_Benchmark_EN.xlsx
in the project directory and run:

    python prepare_benchmark.py

## Results

| Category | Correct | Total | Accuracy |
|---|---:|---:|---:|
| Direct | 5 | 5 | 100% |
| Paraphrased | 2 | 5 | 40% |
| Noisy | 2 | 5 | 40% |
| Unanswerable | 3 | 5 | 60% |
| Overall | 12 | 20 | 60% |

Test date: 2026-12-03

## Limitations

The chatbot relies on predefined keywords and rules.
It cannot understand all possible paraphrases,
automatically correct spelling errors or fully
understand conversational context.

Keyword matching may also produce incorrect
responses to questions outside the knowledge base.

## Possible Improvements

- Expand synonym dictionaries.
- Add spelling correction.
- Improve context-sensitive rules.
- Detect unsupported requests more accurately.
- Evaluate improvements using new test questions.

## Conclusion

The project demonstrates the implementation of a
rule-based NLP chatbot using Python. The system
successfully answers direct FAQ questions and
provides a functional web interface.

The benchmark results demonstrate both the
capabilities and limitations of keyword-based
intent recognition.
