
from openpyxl import load_workbook
from chatbot import get_answer, detect_intent, load_faq
from datetime import date

# Load the prepared benchmark
workbook = load_workbook("TravelGo_Benchmark.xlsx")

test_sheet = workbook["Test cases"]
results_sheet = workbook["Results"]

data = load_faq()

correct = 0
total = 20

# Check that all questions and expected answers exist
for row in range(6, 26):
    if not test_sheet.cell(row, 3).value:
        raise ValueError(f"Missing question in row {row}")

    if not test_sheet.cell(row, 4).value:
        raise ValueError(f"Missing expected answer in row {row}")

# Run all benchmark questions
for row in range(6, 26):

    test_id = test_sheet.cell(row, 1).value
    question = test_sheet.cell(row, 3).value
    expected = test_sheet.cell(row, 4).value

    actual = get_answer(question)
    intent = detect_intent(question)

    # Evaluate the response
    if actual == expected:
        score = 1

        if intent == "unknown":
            explanation = "Correct fallback response."
        else:
            explanation = "Correct answer from faq.json."

    else:
        score = 0

        if intent == "unknown":
            explanation = (
                "The rules failed to recognize "
                "the intended question."
            )

        elif expected == data["fallback"]:
            explanation = (
                "The system matched a keyword but "
                "the requested information is unavailable."
            )

        else:
            explanation = "Incorrect answer or intent."

    correct += score

    # Write actual results to Excel
    test_sheet.cell(row, 5, actual)
    test_sheet.cell(row, 6, score)
    test_sheet.cell(row, 7, explanation)

    # Display each test in the terminal
    print(f"Test: {test_id}")
    print(f"Question: {question}")
    print(f"Expected: {expected}")
    print(f"Actual: {actual}")
    print(f"Intent: {intent}")
    print(f"Score: {score}/1")
    print("-" * 60)

# Calculate accuracy
accuracy = correct / total * 100

# Record test information
results_sheet["C14"] = date.today().isoformat()
results_sheet["D14"] = "Rule-based, deterministic, no model"

# Save completed benchmark
workbook.save("TravelGo_Benchmark_Results.xlsx")

print("\nBENCHMARK RESULTS")
print(f"Correct answers: {correct}/{total}")
print(f"Accuracy: {accuracy:.1f}%")
print("Saved: TravelGo_Benchmark_Results.xlsx")
