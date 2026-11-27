import csv
import os
from datetime import datetime


def save_ticket(ticket, result):

    file_path = "tickets/ticket_history.csv"


    # Create tickets folder if not exists
    os.makedirs("tickets", exist_ok=True)


    file_exists = os.path.isfile(file_path)


    with open(
        file_path,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)


        if not file_exists:
            writer.writerow(
                [
                    "Timestamp",
                    "Customer Issue",
                    "Category",
                    "Priority",
                    "Department",
                    "AI Response"
                ]
            )


        writer.writerow(
            [
                datetime.now(),
                ticket,
                result["category"],
                result["priority"],
                result["department"],
                result["response"]
            ]
        )