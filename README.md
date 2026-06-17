# Sqlite_project
# Command-Line Book Billing System

A terminal-based automated inventory checker and cost calculation tool designed using **Python 3** and an integrated **SQLite3** relational database stream. This script allows a user to rapidly lookup matching records for text queries, view associated book author descriptions, and evaluate bulk order calculations.

---

## 🚀 Architectural Features

- **Relational Integrity Engine:** Implements persistent `books` schema mapping within a local runtime database sandbox (`books.db`).
- **Dynamic Parameterization:** Executes target indexing records securely via SQL parameter substitution bindings (`?`), proactively neutralizing database-level text entry injections.
- **Automated Pricing Logic:** Automatically checks real-time database unit prices against runtime numerical multiplier inputs to print comprehensive checkout bills.

---

## 🛠️ Tech Stack Constants

- **Language:** Python 3.x
- **Database Engine:** SQLite3 (Standard relational cursor model)

---

## 💻 How to Run the Program

### Step 1: Database Seed Provisioning
Before running the main selector engine, initialize your relational database structures and insert default mock reference data rows by launching the script loader:
python create_db.py

Step 2: Running the Billing Terminal Interface
Execute the transaction processing runtime logic:
python main.py

Step 3: Usage Interaction Example
When prompting user entries, interact with the input blocks like this:

Enter Book Title: Think Python
Enter Number of Copies: 5

Book Title: Think Python
Author: Allen B. Downey
Price: 475.0
No. of Copies: 5
Total Cost: 2375.0

⚙️ Core Manifest Explanations
a)create_db.py: Standard initialization utility script responsible for handling localized tables initialization loops (book_id, title, author, price) and compiling preset standard inventory lines.

b)main.py: Driver logic handling terminal input parsing, active transaction cursor calls, data fetching conditions, and mathematical computation handling.

c)books.db: Relational database storage stack container housing active book entry records.
