# SmartDocs Invoice Verification

An AI-powered invoice extraction and verification application built for the SmartDocs Associate Developer challenge.

## 1. Problem Statement

Accounts teams receive many supplier invoices, and manually entering invoice details can take time and lead to mistakes. Incorrect amounts or duplicate invoices can also cause payment problems.

I built this application to make invoice checking easier by extracting invoice information, checking calculations, and identifying duplicate invoices.

## 2. Features

- **PDF Upload:** Upload supplier invoices in PDF format.
- **AI Extraction:** Uses Gemini AI to extract vendor name, invoice number, dates, line items, subtotal, tax, and grand total.
- **Human Review:** Allows users to review and edit extracted information.
- **Calculation Validation:** Checks line-item amounts, subtotal, and grand total using Python.
- **Duplicate Detection:** Checks previously recorded invoices using vendor name and invoice number.
- **Verification Status:** Identifies invoices that need human review or have passed the implemented checks.
- **Database:** Stores invoice records using SQLite.

## 3. Technologies Used

- Python
- Streamlit
- Google Gemini AI
- PyMuPDF
- SQLite
- Pandas

## 4. Setup Instructions

### Prerequisites
- Python 3.10 or later
- A Gemini API key

### Step 1: Clone the repository

```bash
git clone https://github.com/MulpuriNavyasri/SmartDocs-Invoice-Challenge.git
cd SmartDocs-Invoice-Challenge
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the API key

Create a `.env` file in the project folder and add:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Replace the example value with your own API key. Do not upload this file to GitHub.

### Step 5: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 5. Design Choices

I made a few design decisions while building this application:

- **Gemini AI for extraction:** Invoice formats can differ between suppliers, so I used AI to identify invoice details instead of depending only on fixed text positions.
- **Python for validation:** I kept calculation checks separate from AI. Python checks whether line-item amounts, subtotals, and grand totals match.
- **Human review:** Users can edit extracted information before recording an invoice. I didn't want the application to blindly trust AI-generated results.
- **SQLite for duplicate detection:** I used SQLite to store invoice records and check whether the same vendor and invoice number have already been recorded.
- **Streamlit:** I chose Streamlit to build a simple interface without needing a separate frontend and backend.

## 6. Assumptions

Since the challenge did not specify every requirement, I made the following assumptions:

- The initial version would support PDF invoices containing readable text.
- Missing information should remain blank rather than being guessed.
- Different suppliers may use different invoice layouts.
- Calculation mismatches and duplicate invoices should require human review.
- Duplicate detection would initially use vendor name and invoice number.
- The application would assist with invoice verification, not make payment decisions.

## 7. Known Limitations

- Scanned PDFs without readable text are not supported because OCR has not been implemented.
- AI extraction may not always be accurate, so users must review the extracted information.
- Duplicate detection currently depends on vendor name and invoice number.
- Advanced GST validation and multiple-currency rules are not implemented.
- The application records invoice information but does not approve or process payments.
- SQLite is used for this prototype; it is not designed as a production-scale multi-user financial system.

## 8. Testing

I created five sample PDF invoices to test different situations:

1. Normal invoice.
2. Invoice with different formatting.
3. Invoice with a missing due date.
4. Invoice with an incorrect line-item amount.
5. Invoice with an incorrect grand total.

I also tested duplicate invoice detection and missing invoice number validation.

More details are available in [VERIFICATION.md](VERIFICATION.md).

## 9. AI Assistance

I used ChatGPT to help understand the problem, plan the application, work through coding issues, debug errors, and improve documentation. Gemini AI is integrated into the application for invoice information extraction.

I reviewed the implementation and tested the application with different invoice scenarios. I used Python for calculation validation instead of relying on AI for financial checks.

## 10. Final Note

This project is a prototype designed to make invoice checking easier and help identify possible errors. Human review is required before any financial decision is made.