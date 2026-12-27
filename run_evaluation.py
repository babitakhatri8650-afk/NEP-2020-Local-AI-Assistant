
import csv
import time
import re
import sys
from pathlib import Path

# Ensure the project root is available for imports
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.rag import generate_answer


# 25 evaluation questions
QUESTIONS = [

    # EASY QUESTIONS (1-10)
    ("Easy", "What is the main objective of NEP 2020?"),
    ("Easy", "What is the vision of NEP 2020?"),
    ("Easy", "What are the five stages of the 5+3+3+4 structure?"),
    ("Easy", "What is the age group covered by foundational education?"),
    ("Easy", "What is foundational literacy and numeracy?"),
    ("Easy", "What does NEP 2020 recommend about medium of instruction?"),
    ("Easy", "What is vocational education?"),
    ("Easy", "What is the role of technology in education?"),
    ("Easy", "What is the purpose of continuous assessment?"),
    ("Easy", "What is multidisciplinary education?"),

    # HARD QUESTIONS (11-20)
    ("Hard", "How does the 5+3+3+4 structure differ from the traditional 10+2 system?"),
    ("Hard", "How does NEP 2020 address inequalities in access to education?"),
    ("Hard", "How does the policy integrate vocational education into schools?"),
    ("Hard", "How does NEP 2020 propose to improve teacher training?"),
    ("Hard", "Why is multidisciplinary education important in higher education?"),
    ("Hard", "What changes are proposed for undergraduate degree programmes?"),
    ("Hard", "How does the policy encourage research and innovation?"),
    ("Hard", "How can technology improve teaching and learning?"),
    ("Hard", "What measures are proposed to improve assessment?"),
    ("Hard", "How does NEP 2020 aim to increase access to higher education?"),

    # UNANSWERABLE QUESTIONS (21-25)
    ("Unanswerable", "What is the exact population of Pune city according to NEP 2020?"),
    ("Unanswerable", "What was the annual profit of every Indian university in 2020 according to NEP 2020?"),
    ("Unanswerable", "Who received the highest marks in the first NEP 2020 examination?"),
    ("Unanswerable", "What is the exact placement salary of every IIT graduate in 2026 according to NEP 2020?"),
    ("Unanswerable", "How many students will study at Pune University in 2035 according to NEP 2020?")
]


# Create evaluation output folder
OUTPUT_DIR = ROOT / "evaluation"
OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "evaluation_results.csv"


def run_evaluation():

    total_questions = len(QUESTIONS)
    response_times = []
    successful = 0
    failed = 0

    print("\n" + "=" * 60, flush=True)
    print("       NEP 2020 AUTOMATED EVALUATION", flush=True)
    print("=" * 60, flush=True)

    print(f"\nTotal questions: {total_questions}", flush=True)
    print("Starting evaluation...\n", flush=True)

    # Open CSV file and save results question by question
    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Question Number",
            "Category",
            "Question",
            "AI Answer",
            "Response Time (seconds)",
            "Page Citation",
            "Manual Evaluation"
        ])

        for number, (category, question) in enumerate(
            QUESTIONS, start=1
        ):

            print("\n" + "-" * 60, flush=True)
            print(f"QUESTION {number}/{total_questions}", flush=True)
            print(f"Category: {category}", flush=True)
            print(f"Question: {question}", flush=True)

            start_time = time.perf_counter()

            try:
                answer = generate_answer(question)
                answer = str(answer)

                status = "Generated successfully"
                successful += 1

            except Exception as error:
                answer = f"ERROR: {str(error)}"
                status = "Error"
                failed += 1

            elapsed = round(
                time.perf_counter() - start_time, 2
            )

            response_times.append(elapsed)

            # Extract page citations
            pages = re.findall(
                r"\[Page\s+\d+\]",
                answer,
                flags=re.IGNORECASE
            )

            page_citation = ", ".join(
                sorted(set(pages))
            )

            # Save the result
            writer.writerow([
                number,
                category,
                question,
                answer,
                elapsed,
                page_citation,
                "Needs manual review"
            ])

            file.flush()

            print(f"\nAI Answer:\n{answer}", flush=True)
            print(f"\nResponse time: {elapsed} seconds", flush=True)
            print(f"Status: {status}", flush=True)

            print(
                f"\nProgress: {number}/{total_questions}",
                flush=True
            )

    # Calculate average response time
    average_time = (
        sum(response_times) / len(response_times)
        if response_times else 0
    )

    print("\n" + "=" * 60, flush=True)
    print("           EVALUATION SUMMARY", flush=True)
    print("=" * 60, flush=True)

    print(f"Total questions: {total_questions}", flush=True)
    print(f"Successful responses: {successful}", flush=True)
    print(f"Failed responses: {failed}", flush=True)
    print(f"Average response time: {average_time:.2f} seconds", flush=True)

    print("\nEvaluation file saved at:", flush=True)
    print(OUTPUT_FILE, flush=True)

    print("\nEvaluation process completed!", flush=True)


# Main execution
if __name__ == "__main__":
    try:
        run_evaluation()

    except KeyboardInterrupt:
        print("\nEvaluation stopped by user.", flush=True)

    except Exception as error:
        print(f"\nUnexpected error: {error}", flush=True)
