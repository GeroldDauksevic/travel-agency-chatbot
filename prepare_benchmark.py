
from openpyxl import load_workbook
from chatbot import load_faq

# Load the knowledge base
data = load_faq()

# Load the teacher's Excel template
workbook = load_workbook("FAQ_Benchmark_EN.xlsx")

test_sheet = workbook["Test cases"]
results_sheet = workbook["Results"]

# Prepare 20 benchmark questions
test_cases = [
    # Direct questions
    ("Where can I book a holiday?", "booking"),
    ("How do I cancel a trip?", "cancellation"),
    ("Which payment methods are supported?", "payment"),
    ("Is travel insurance available?", "insurance"),
    ("What determines my baggage allowance?", "baggage"),

    # Paraphrased questions
    ("Who should I contact to arrange a holiday?", "booking"),
    ("I no longer want to travel. Who should I contact?", "cancellation"),
    ("Is it possible to use a credit card?", "payment"),
    ("Can I get extra protection for my journey?", "insurance"),
    ("Does my airline decide how much luggage I can take?", "baggage"),

    # Noisy questions
    ("how can i boook a holiday???", "booking"),
    ("HOW CAN I CANCEL MY TRP!!!", "cancellation"),
    ("what paymant methods do u accept?", "payment"),
    ("Is   INSURANCE   availble???", "insurance"),
    ("what determines my bagage allowance?", "baggage"),

    # Unanswerable questions
    ("What will the weather be in Rome tomorrow?", "unknown"),
    ("What is my hotel reservation number?", "unknown"),
    ("How much does travel insurance cost?", "unknown"),
    ("What is your company's phone number?", "unknown"),
    ("Can you tell me my passport number?", "unknown")
]

# Fill questions and expected answers
for row, (question, intent) in enumerate(test_cases, start=6):

    if intent in data["faq"]:
        expected_answer = data["faq"][intent]["answer"]
    else:
        expected_answer = data["fallback"]

    test_sheet.cell(row=row, column=3, value=question)
    test_sheet.cell(row=row, column=4, value=expected_answer)

# Fill project information
results_sheet["C12"] = "Travel Agency"
results_sheet["D12"] = "Rule-based system"
results_sheet["C13"] = "TravelGo v1.0"
results_sheet["D13"] = "benchmark_version.txt"

# Save a new Excel file
workbook.save("TravelGo_Benchmark.xlsx")

print("Benchmark successfully prepared.")
print("20 questions and expected answers added.")
print("Output file: TravelGo_Benchmark.xlsx")
