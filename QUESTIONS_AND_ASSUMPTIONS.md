# Questions and Assumptions

## Questions for the Customer

1. Which invoice formats should the system support: PDF only, or scanned images as well?
2. Which fields are mandatory before an invoice can be recorded?
3. Should duplicate detection consider only vendor name and invoice number, or also invoice date and amount?
4. How should the system handle invoices with different currencies?
5. Should invoices with calculation mismatches be rejected automatically or sent for manual review?
6. Does the organisation have specific GST validation rules?
7. Who is authorised to approve an invoice for payment?

## Assumptions Made

1. The initial version accepts PDF invoices.
2. Invoice information extracted by AI is not automatically trusted.
3. A human clerk must review and confirm extracted information.
4. Missing or unclear information must not be invented by AI.
5. Line-item amounts are checked using quantity multiplied by unit price.
6. Subtotal, tax and grand total are checked independently.
7. Duplicate detection uses vendor name and invoice number.
8. Invoices with validation errors are not recorded.
9. Recording an invoice does not mean that payment has been approved.
10. The initial version uses INR for testing.

## Important Design Decision

AI is used for reading and extracting invoice information. Python validation rules are used for arithmetic checks, and SQLite is used to detect previously recorded invoices.

The final decision remains with a human clerk. The system does not independently approve payments.

## Limitations

- Scanned PDFs without readable text are not currently supported.
- Duplicate detection is based on vendor name and invoice number.
- Advanced GST verification and multi-currency conversion are not implemented.
- AI extraction can make mistakes, so human review is necessary.

