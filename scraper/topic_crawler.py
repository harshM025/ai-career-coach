import json
import os
from gfg_scraper import scrape_gfg_article


SUBJECT_TOPICS = {

    "OOP": {
        "Encapsulation":
        "https://www.geeksforgeeks.org/encapsulation-in-cpp/",

        "Polymorphism":
        "https://www.geeksforgeeks.org/polymorphism-in-cpp/",

        "Inheritance":
        "https://www.geeksforgeeks.org/inheritance-in-cpp/",

        "Abstraction":
        "https://www.geeksforgeeks.org/abstraction-in-cpp/",

        "Virtual Functions":
        "https://www.geeksforgeeks.org/virtual-functions-and-runtime-polymorphism-in-cpp/"
    },


    "PYTHON": {

        "Data Types":
        "https://www.geeksforgeeks.org/python-data-types/",

        "Loops":
        "https://www.geeksforgeeks.org/python-loops/",

        "Functions":
        "https://www.geeksforgeeks.org/functions-in-python/",

        "Lists":
        "https://www.geeksforgeeks.org/python-lists/",

        "Dictionaries":
        "https://www.geeksforgeeks.org/python-dictionary/"
    },


    "DSA": {

        "Array":
        "https://www.geeksforgeeks.org/array-data-structure/",

        "Stack":
        "https://www.geeksforgeeks.org/stack-data-structure/",

        "Queue":
        "https://www.geeksforgeeks.org/queue-data-structure/",

        "Linked List":
        "https://www.geeksforgeeks.org/data-structures/linked-list/",

        "Binary Tree":
        "https://www.geeksforgeeks.org/binary-tree-data-structure/"
    },


    "DBMS": {

        "DBMS Introduction":
        "https://www.geeksforgeeks.org/dbms/",

        "ER Model":
        "https://www.geeksforgeeks.org/introduction-of-er-model/",

        "Normalization":
        "https://www.geeksforgeeks.org/normalization-in-dbms/",

        "SQL":
        "https://www.geeksforgeeks.org/sql-tutorial/",

        "Transactions":
        "https://www.geeksforgeeks.org/transaction-management-in-dbms/"
    },


    "OS": {

        "Operating System":
        "https://www.geeksforgeeks.org/operating-systems/",

        "Process":
        "https://www.geeksforgeeks.org/introduction-of-process-management/",

        "CPU Scheduling":
        "https://www.geeksforgeeks.org/cpu-scheduling-in-operating-systems/",

        "Deadlock":
        "https://www.geeksforgeeks.org/deadlock-in-operating-system/",

        "Memory Management":
        "https://www.geeksforgeeks.org/memory-management-in-operating-system/"
    }
}


def crawl_all_subjects():

    dataset = []

    for subject, topics in SUBJECT_TOPICS.items():

        print("\nProcessing Subject:", subject)

        for topic, url in topics.items():

            print("Scraping:", topic)

            data = scrape_gfg_article(url)

            if data:
                data["subject"] = subject
                data["topic"] = topic

                dataset.append(data)

    os.makedirs("data", exist_ok=True)

    with open("data/knowledge_base.json", "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=4, ensure_ascii=False)

    print("\nDataset saved!")
    print("Total articles:", len(dataset))


if __name__ == "__main__":
    crawl_all_subjects()