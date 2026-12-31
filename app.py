
import streamlit as st
import pandas as pd

from modules.extractor import (
    extract_text_from_pdf,
    extract_invoice_details
)

from modules.validator import validate_invoice

from modules.database import (
    create_database,
    check_duplicate,
    save_invoice
)

# Page configuration
st.set_page_config(
    page_title="SmartDocs Invoice Verification",
    page_icon="📄",
    layout="wide"
)

create_database()

st.title("📄 SmartDocs Invoice Verification")

st.write(
    "Extract, review, validate and detect duplicate supplier invoices."
)

st.divider()

# Store extracted details between Streamlit reruns
if "invoice_details" not in st.session_state:
    st.session_state.invoice_details = None

# Upload invoice
st.subheader("1. Upload Invoice")

uploaded_file = st.file_uploader(
    "Choose a PDF invoice",
    type=["pdf"],
    key="invoice_upload"
)

if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Extract Invoice Details"):

        with st.spinner("Reading invoice..."):
            invoice_text, error = extract_text_from_pdf(uploaded_file)

        if error:
            st.error(error)

        else:
            with st.spinner("Gemini AI is analyzing the invoice..."):
                details, ai_error = extract_invoice_details(invoice_text)

            if ai_error:
                st.error(ai_error)

            else:
                st.session_state.invoice_details = details
                st.success("Invoice details extracted successfully!")

# Human review section
details = st.session_state.invoice_details

if details is not None:

    st.divider()
    st.subheader("2. Human Review and Editing")

    st.info(
        "Review the extracted information. Correct any mistakes before saving."
    )

    with st.form("invoice_review_form"):

        st.markdown("**Vendor Information**")

        vendor_name = st.text_input(
            "Vendor Name",
            value=str(details.get("vendor_name") or "")
        )

        invoice_number = st.text_input(
            "Invoice Number",
            value=str(details.get("invoice_number") or "")
        )

        invoice_date = st.text_input(
            "Invoice Date",
            value=str(details.get("invoice_date") or "")
        )

        due_date = st.text_input(
            "Due Date",
            value=str(details.get("due_date") or "")
        )

        currency = st.text_input(
            "Currency",
            value=str(details.get("currency") or "INR")
        )

        st.divider()
        st.markdown("**Line Items**")

        line_items = details.get("line_items") or []

        item_data = []

        for item in line_items:
            item_data.append({
                "description": item.get("description") or "",
                "quantity": item.get("quantity") or 0,
                "unit_price": item.get("unit_price") or 0,
                "amount": item.get("amount") or 0
            })

        if not item_data:
            item_data = [{
                "description": "",
                "quantity": 0,
                "unit_price": 0,
                "amount": 0
            }]

        edited_items = st.data_editor(
            pd.DataFrame(item_data),
            num_rows="dynamic",
            use_container_width=True
        )

        st.divider()
        st.markdown("**Invoice Totals**")

        col1, col2, col3 = st.columns(3)

        subtotal = col1.number_input(
            "Subtotal",
            min_value=0.0,
            value=float(details.get("subtotal") or 0),
            step=0.01
        )

        tax = col2.number_input(
            "Tax",
            min_value=0.0,
            value=float(details.get("tax") or 0),
            step=0.01
        )

        grand_total = col3.number_input(
            "Grand Total",
            min_value=0.0,
            value=float(details.get("grand_total") or 0),
            step=0.01
        )

        confirm = st.form_submit_button("Confirm and Save Invoice")

    # Process the clerk's confirmation
    if confirm:

        edited_details = {
            "vendor_name": vendor_name.strip(),
            "invoice_number": invoice_number.strip(),
            "invoice_date": invoice_date.strip(),
            "due_date": due_date.strip(),
            "currency": currency.strip(),
            "line_items": edited_items.to_dict(orient="records"),
            "subtotal": subtotal,
            "tax": tax,
            "grand_total": grand_total,
            "missing_fields": details.get("missing_fields") or []
        }

        # Check required information
        required_fields = {
            "Vendor Name": vendor_name,
            "Invoice Number": invoice_number,
            "Invoice Date": invoice_date,
            "Currency": currency
        }

        missing = [
            field for field, value in required_fields.items()
            if not value.strip()
        ]

        if missing:
            st.error(
                "Please complete: " + ", ".join(missing)
            )

        elif not edited_details["line_items"]:
            st.error("Please provide at least one line item.")

        else:

            st.divider()
            st.subheader("3. Final Verification")

            validation = validate_invoice(edited_details)
            st.subheader("Verification Status")

        if validation["status"] == "NEEDS HUMAN REVIEW":
            st.error(validation["status"])

        elif validation["status"] == "INCOMPLETE - HUMAN REVIEW REQUIRED":
            st.warning(validation["status"])

        else:
            st.success(validation["status"])

            if validation["checks"]:
                for check in validation["checks"]:
                    st.success(check)

            if validation["issues"]:
                for issue in validation["issues"]:
                    st.error(issue)

                st.warning(
                    "Invoice not saved. Please correct the issues first."
                )

            else:

                # Check duplicate before saving
                duplicate = check_duplicate(
                    vendor_name,
                    invoice_number
                )

                if duplicate:
                    st.error("Possible duplicate invoice detected!")
                    st.write("Previously recorded invoice:", duplicate)

                    st.warning(
                        "Invoice not saved again. Human investigation required."
                    )

                else:
                    save_invoice(edited_details)

                    st.success("Invoice reviewed and recorded successfully!")

                    st.info(
                        "Recorded for tracking. This is not payment approval."
                    )

                    st.session_state.invoice_details = None
                    st.rerun()

else:
    if uploaded_file is None:
        st.info("Upload a PDF invoice to begin.")

st.divider()

st.caption("SmartDocs Invoice Challenge | Associate Developer")
