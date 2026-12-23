# E-Commerce Product Recommendation Engine

Capstone prototype built with **MariaDB** (XAMPP / phpMyAdmin) and **Python** (`mysql-connector-python`) to recommend products by style tag, budget tier, and interaction history.

## Repository Contents
- `Complete Updated Python Script.py` — Parameterized SQL queries for price-tier splits (`<=` and `>`) and user-specific recommendations with `NOT IN` history exclusion.
- `ecommerce-recommendation-paper.docx` — Full capstone report, system design, validation table, and embedded screenshots.

## Architecture & Highlights
- **Relational Schema:** `ecommerce_recommendation` with `users`, `products`, and `interactions` tables.
- **Query Safety:** Parameterized placeholders (`%s`) to mitigate SQL injection.
- **Local Validation:** `0.0007s–0.0061s` execution range; 100% pass across attribute, budget-boundary, and repeat-item checks on a synthetic catalog.

## Quick Local Setup
1. Start MySQL/MariaDB via XAMPP and create the `ecommerce_recommendation` database.
2. Install the driver: `pip install mysql-connector-python`
3. Update connection settings if needed, then run `Complete Updated Python Script.py`.

## Trade-Offs & Next Steps
- Relies on manual `aesthetic_tag` curation and strict matching (can narrow discovery / filter bubbles).
- Planned improvements: export `schema.sql`, add `requirements.txt`, support weighted interactions, and expose via FastAPI/Flask.
