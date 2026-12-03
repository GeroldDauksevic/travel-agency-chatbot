
from openpyxl import load_workbook


workbook = load_workbook("TravelGo_Benchmark_Results.xlsx")
sheet = workbook["Test cases"]

failure_analysis = {
    "P1": (
        "Semantic matching error. The system does not "
        "recognize 'arrange a holiday' as a booking request."
    ),

    "P2": (
        "Semantic matching error. The system cannot "
        "recognize indirect cancellation requests."
    ),

    "P4": (
        "Semantic matching error. The system does not "
        "associate 'extra protection' with travel insurance."
    ),

    "K1": (
        "Spelling error. The word 'boook' does not "
        "match the keyword 'book'."
    ),

    "K3": (
        "Spelling error. The word 'paymant' does not "
        "match the keyword 'payment'."
    ),

    "K5": (
        "Spelling error. The word 'bagage' does not "
        "match the keyword 'baggage'."
    ),

    "N2": (
        "False positive. The keyword 'reservation' "
        "triggers a booking response, but personal "
        "reservation information is unavailable."
    ),

    "N3": (
        "False positive. The keyword 'insurance' "
        "triggers a general response, but insurance "
        "pricing information is unavailable."
    )
}

errors = 0

for row in range(6, 26):

    test_id = sheet.cell(row, 1).value
    question = sheet.cell(row, 3).value
    expected = sheet.cell(row, 4).value
    actual = sheet.cell(row, 5).value
    score = sheet.cell(row, 6).value

    if score == 0:
        errors += 1

        explanation = failure_analysis.get(
            test_id,
            "Unexpected failure. Manual analysis required."
        )

        sheet.cell(row, 7, explanation)

        print(f"Test: {test_id}")
        print(f"Question: {question}")
        print(f"Expected: {expected}")
        print(f"Actual: {actual}")
        print(f"Explanation: {explanation}")
        print("-" * 60)

workbook.save("TravelGo_Benchmark_Analyzed.xlsx")

print(f"\nTotal errors: {errors}")
print("Error analysis completed.")
print("Saved: TravelGo_Benchmark_Analyzed.xlsx")
