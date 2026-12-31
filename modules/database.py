

import sqlite3

DATABASE_NAME = "invoices.db"


def create_database():
    """Create the invoice database if it does not exist."""

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vendor_name TEXT,
            invoice_number TEXT,
            grand_total REAL
        )
    """)

    connection.commit()
    connection.close()


def check_duplicate(vendor_name, invoice_number):
    """Check whether this vendor and invoice number already exist."""

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, vendor_name, invoice_number, grand_total
        FROM invoices
        WHERE LOWER(TRIM(vendor_name)) = LOWER(TRIM(?))
        AND LOWER(TRIM(invoice_number)) = LOWER(TRIM(?))
    """, (vendor_name, invoice_number))

    result = cursor.fetchone()

    connection.close()

    return result


def save_invoice(details):
    """Save an invoice after checking for duplicates."""

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO invoices (
            vendor_name,
            invoice_number,
            grand_total
        )
        VALUES (?, ?, ?)
    """, (
        details.get("vendor_name"),
        details.get("invoice_number"),
        details.get("grand_total")
    ))

    connection.commit()
    connection.close()
