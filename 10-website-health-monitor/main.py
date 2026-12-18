
import csv
import json
import os
from datetime import datetime

from monitor import check_website


def load_config():
    with open("config.json", "r", encoding="utf-8") as file:
        return json.load(file)


def save_results(results):
    os.makedirs("output", exist_ok=True)

    file_path = "output/monitoring_history.csv"

    fieldnames = [
        "timestamp",
        "url",
        "status_code",
        "response_time_ms",
        "status",
        "error"
    ]

    file_exists = os.path.exists(file_path)

    with open(
        file_path,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        if not file_exists:
            writer.writeheader()

        for result in results:
            writer.writerow({
                "timestamp": datetime.now().isoformat(
                    timespec="seconds"
                ),
                **result
            })


def display_summary(results):
    total = len(results)
    up = sum(
        result["status"] == "UP"
        for result in results
    )
    down = total - up

    print("\n=== MONITORING SUMMARY ===")
    print("Total websites:", total)
    print("Websites UP:", up)
    print("Websites DOWN:", down)

    if total:
        print(
            "Availability:",
            f"{(up / total) * 100:.2f}%"
        )


def main():
    config = load_config()

    websites = config["websites"]
    timeout = config.get("timeout", 10)

    results = []

    print("=== WEBSITE HEALTH MONITOR ===")

    for url in websites:
        result = check_website(url, timeout)
        results.append(result)

        print(
            f'{result["url"]} | '
            f'{result["status"]} | '
            f'{result["response_time_ms"]} ms'
        )

    save_results(results)
    display_summary(results)

    print("\nResults saved to output/monitoring_history.csv")


if __name__ == "__main__":
    main()
