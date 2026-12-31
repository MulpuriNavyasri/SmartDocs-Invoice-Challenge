# SmartDocs Invoice Verification

A simple AI-powered invoice extraction and verification application built for the SmartDocs Associate Developer challenge.

## Problem Statement

Accounts teams often receive large numbers of supplier invoices in PDF format. Manually entering invoice details takes time and can lead to errors, including duplicate payments.

This application helps reduce manual work by extracting invoice information, checking calculations, and identifying possible duplicate invoices.

## Features

- **PDF Upload:** Upload supplier invoices in PDF format.
- **AI Extraction:** Extract vendor name, invoice number, dates, line items, subtotal, tax and grand total using Gemini AI.
- **Human Review:** Allow users to review and edit extracted information.
- **Calculation Validation:** Check line-item calculations, subtotal and grand total.
- **Duplicate Detection:** Identify previously recorded invoices using vendor name and invoice number.
- **Verification Status:** Display whether an invoice needs human review or has passed validation.
- **Database:** Store verified invoice records using SQLite.

## Technologies Used

- Python
- Streamlit
- Google Gemini AI
- PyMuPDF
- SQLite
- Pandas

## Project Structure

```text
SmartDocs-Invoice-Challenge/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── VERIFICATION.md
├── QUESTIONS_AND_ASSUMPTIONS.md
│
├── modules/
│   ├── extractor.py
│   ├── validator.py
│   └── database.py
│
└── test_invoices/
    ├── generate_test_invoices.py
    ├── 01_normal_invoice.pdf
    ├── 02_messy_invoice.pdf
    ├── 03_missing_due_date.pdf
    ├── 04_wrong_line_amount.pdf
    └── 05_wrong_grand_total.pdf