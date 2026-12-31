import os
import fitz

OUTPUT_FOLDER = os.path.dirname(os.path.abspath(__file__))

invoices = [
    {
        "filename": "01_normal_invoice.pdf",
        "content": """
GREENFIELD OFFICE SUPPLIES
12 Market Road, Hyderabad, Telangana

INVOICE
Invoice Number: GF-2027-1001
Invoice Date: 01-Jan-2027
Due Date: 31-Jan-2027
Currency: INR

Description          Quantity   Unit Price   Amount
A4 Paper             10         250          2500
Printer Toner        2          1500         3000

Subtotal: 5500
GST (18%): 990
Grand Total: 6490
"""
    },
    {
        "filename": "02_messy_invoice.pdf",
        "content": """
             CITY TECH TRADERS

Invoice No : CT-2088
Date       : 02/01/2027
Payment Due: 01/02/2027

ITEM DETAILS:
USB Keyboard       Qty: 5     Rate: 400    Total: 2000
Wireless Mouse     Qty: 3     Rate: 500    Total: 1500

Sub Total : INR 3500
Tax 18%   : INR 630
TOTAL DUE : INR 4130

Thank you for your business!
"""
    },
    {
        "filename": "03_missing_due_date.pdf",
        "content": """
SUNRISE STATIONERY
Hyderabad, Telangana

TAX INVOICE
Invoice Number: SS-301
Invoice Date: 03-Jan-2027
Due Date:

Description          Quantity   Unit Price   Amount
Notebooks            10         100          1000
Pens                 20         10           200

Subtotal: 1200
Tax: 216
Grand Total: 1416
Currency: INR
"""
    },
    {
        "filename": "04_wrong_line_amount.pdf",
        "content": """
BRIGHT OFFICE MART
Hyderabad, Telangana

Invoice Number: BOM-404
Invoice Date: 04-Jan-2027
Due Date: 03-Feb-2027
Currency: INR

Description          Quantity   Unit Price   Amount
Office Chairs        4          125          600

Subtotal: 600
Tax: 108
Grand Total: 708
"""
    },
    {
        "filename": "05_wrong_grand_total.pdf",
        "content": """
METRO SUPPLIES
Hyderabad, Telangana

Invoice Number: MS-505
Invoice Date: 05-Jan-2027
Due Date: 04-Feb-2027
Currency: INR

Description          Quantity   Unit Price   Amount
Office Tables        2          500          1000

Subtotal: 1000
GST (18%): 180
Grand Total: 1300
"""
    }
]

for invoice in invoices:
    document = fitz.open()
    page = document.new_page()

    page.insert_textbox(
        fitz.Rect(50, 50, 550, 750),
        invoice["content"],
        fontsize=12,
        fontname="cour"
    )

    file_path = os.path.join(
        OUTPUT_FOLDER,
        invoice["filename"]
    )

    document.save(file_path)
    document.close()

    print("Created:", invoice["filename"])

print("\nAll five test invoices have been created!")