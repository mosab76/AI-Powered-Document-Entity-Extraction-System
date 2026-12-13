# Sayed Abdul Sattar — Integration & Output Validation (Part 06)

This module handles post-processing, data validation, and structured export for the invoice extraction pipeline:

- **Schema Validation (Pydantic):** Enforces strict data types and structure using `InvoiceSchema` and `LineItemSchema`.
- **Arithmetic Consistency Check:** Verifies line-item totals (`quantity × unit_price`) and invoice totals (`subtotal + tax = total_amount`), triggering a higher-resolution retry if discrepancies are detected.
- **Structured Export:**
  - `extracted_invoice.json`: Standardized JSON output for API/system integration.
  - `extracted_invoice.xlsx`: Multi-sheet Excel workbook (`Summary` and `Line_Items`) for accounting review.
