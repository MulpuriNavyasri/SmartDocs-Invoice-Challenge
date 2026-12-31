# Verification Log

## Test Environment
- Application: SmartDocs Invoice Verification
- Interface: Streamlit
- PDF extraction: PyMuPDF
- AI extraction: Gemini 3.5 Flash Lite
- Database: SQLite

## Test Invoice Used

- Vendor: Greenfield Office Supplies
- Invoice Number: GF-2026-1042
- Grand Total: ₹7,198
- Type: Fictional invoice created for testing.

## Test Results

| No. | Test Invoice | Test Scenario | Observed Result |
|---|---|---|---|
| 1 | 01_normal_invoice.pdf | Normal invoice extraction | Correct details extracted |
| 2 | 02_messy_invoice.pdf | Different invoice formatting | Details extracted correctly |
| 3 | 03_missing_due_date.pdf | Missing due date | Due date correctly left blank |
| 4 | 04_wrong_line_amount.pdf | Incorrect line-item amount | Calculation mismatch detected; saving prevented |
| 5 | 05_wrong_grand_total.pdf | Incorrect grand total | Total mismatch detected; saving prevented |

## Additional Verification

- Duplicate invoice detection was tested separately using the same invoice twice.
- Missing invoice number validation was tested separately.
- Incorrect calculations were checked independently of AI extraction.

## Known Limitations

- Scanned PDFs without readable text are not currently supported.
- AI-extracted information requires human review.
- Duplicate detection currently uses vendor name and invoice number.
- The application records invoices but does not authorize payments.

