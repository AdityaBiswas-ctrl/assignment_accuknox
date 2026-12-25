import base64
import json
import re
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import requests


API_URL = (
    "https://api.github.com/repos/JGerich/Json_students_scores/"
    "contents/code"
)
OUTPUT_PATH = Path(__file__).resolve().parent / "student_scores_bar_chart.png"


def fetch_student_data():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    api_result = response.json()

    encoded_content = api_result.get("content")
    if encoded_content:
        source_code = base64.b64decode(encoded_content).decode("utf-8")
        json_match = re.search(
            r'json_string\s*=\s*"""\s*(.*?)\s*"""',
            source_code,
            re.DOTALL,
        )
        if json_match:
            return json.loads(json_match.group(1))

    if isinstance(api_result, dict) and "students" in api_result:
        return api_result
    raise ValueError("The API response did not contain valid student data.")

def calculate_average_scores(data):
    averages = []
    for student in data.get("students", []):
        name = str(student.get("name", "Unknown")).strip()
        scores = [
            float(score)
            for score in student.get("scores", [])
            if isinstance(score, (int, float))
        ]
        if name and scores:
            averages.append((name, mean(scores)))

    if not averages:
        raise ValueError("No valid student scores were found.")
    return averages


def create_bar_chart(averages):
    names = [item[0] for item in averages]
    scores = [item[1] for item in averages]

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, scores, color="steelblue")
    plt.title("Average Test Score by Student")
    plt.xlabel("Student")
    plt.ylabel("Average Score")
    plt.ylim(0, 100)
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    for bar, score in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            f"{score:.2f}",
            ha="center",
        )

    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=150)
    plt.close()


def main():
    data = fetch_student_data()
    averages = calculate_average_scores(data)

    print("Average score for each student:")
    for name, average_score in averages:
        print(f"{name}: {average_score:.2f}")

    overall_average = mean(score for _, score in averages)
    print(f"\nOverall average: {overall_average:.2f}")

    create_bar_chart(averages)
    print(f"Bar chart saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()