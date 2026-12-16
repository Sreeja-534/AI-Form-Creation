
# import io
# import re

# import pandas as pd
# from docxtpl import DocxTemplate
# from pypdf import PdfReader, PdfWriter


# def read_excel(file):
#     df = pd.read_excel(file)
#     df.columns = df.columns.astype(str).str.strip()
#     return df


# def find_employee(df, employee_id, id_column):
#     employee = df[
#         df[id_column].astype(str).str.strip()
#         == str(employee_id).strip()
#     ]

#     if employee.empty:
#         raise ValueError("Employee not found in Excel.")

#     if len(employee) > 1:
#         raise ValueError("Duplicate employee IDs found.")

#     return employee.iloc[0].to_dict()


# def get_form_fields(file_bytes, file_type):

#     if file_type == "docx":
#         doc = DocxTemplate(io.BytesIO(file_bytes))
#         return list(doc.get_undeclared_template_variables())

#     if file_type == "pdf":
#         reader = PdfReader(io.BytesIO(file_bytes))
#         fields = reader.get_fields() or {}
#         return list(fields.keys())

#     raise ValueError("Unsupported form format.")


# def populate_form(file_bytes, file_type, mapping, employee):

#     context = {}

#     for placeholder, column in mapping.items():

#         if column and column in employee:
#             value = employee[column]

#             if pd.isna(value):
#                 value = ""

#             context[placeholder] = str(value)

#     if file_type == "docx":

#         doc = DocxTemplate(io.BytesIO(file_bytes))
#         doc.render(context)

#         output = io.BytesIO()
#         doc.save(output)

#         return output.getvalue(), "docx"

#     if file_type == "pdf":

#         reader = PdfReader(io.BytesIO(file_bytes))
#         writer = PdfWriter()
#         writer.clone_document_from_reader(reader)

#         for page in writer.pages:
#             writer.update_page_form_field_values(
#                 page,
#                 context,
#                 auto_regenerate=False
#             )

#         output = io.BytesIO()
#         writer.write(output)

#         return output.getvalue(), "pdf"

#     raise ValueError("Unsupported file format.")



import io
import re

import pandas as pd
from docxtpl import DocxTemplate
from docx import Document
from pypdf import PdfReader, PdfWriter


def read_excel(file):
    df = pd.read_excel(file)
    df.columns = df.columns.astype(str).str.strip()
    return df


def find_employee(df, employee_id, id_column):
    employee = df[
        df[id_column].astype(str).str.strip()
        == str(employee_id).strip()
    ]

    if employee.empty:
        raise ValueError("Employee not found in Excel.")

    if len(employee) > 1:
        raise ValueError("Duplicate employee IDs found.")

    return employee.iloc[0].to_dict()


def normalize_field_name(value):
    """Normalize field names for matching."""
    return re.sub(r"[^a-z0-9]", "", str(value).lower())


def get_form_fields(file_bytes, file_type):

    if file_type == "docx":

        doc = DocxTemplate(io.BytesIO(file_bytes))

        # 1. Detect existing {{placeholder}} fields
        fields = list(doc.get_undeclared_template_variables())

        # 2. Detect blank cells under table headings
        word_doc = Document(io.BytesIO(file_bytes))

        for table in word_doc.tables:

            if len(table.rows) < 2:
                continue

            # First row contains the field headings
            headers = [
                cell.text.strip()
                for cell in table.rows[0].cells
            ]

            # Check the remaining rows for empty cells
            for row in table.rows[1:]:

                for index, cell in enumerate(row.cells):

                    if index >= len(headers):
                        continue

                    header = headers[index]

                    if header and not cell.text.strip():

                        if header not in fields:
                            fields.append(header)

        return fields

    if file_type == "pdf":

        reader = PdfReader(io.BytesIO(file_bytes))
        fields = reader.get_fields() or {}

        return list(fields.keys())

    raise ValueError("Unsupported form format.")


def populate_form(file_bytes, file_type, mapping, employee):

    context = {}

    # Prepare employee values
    for field, column in mapping.items():

        if column and column in employee:

            value = employee[column]

            if pd.isna(value):
                value = ""

            context[field] = str(value)

    if file_type == "docx":

        # First populate normal {{placeholder}} fields
        template = DocxTemplate(io.BytesIO(file_bytes))
        template.render(context)

        rendered_file = io.BytesIO()
        template.save(rendered_file)

        rendered_file.seek(0)

        # Reopen the generated document to fill blank table cells
        word_doc = Document(rendered_file)

        # Create a normalized mapping for table headings
        normalized_mapping = {
            normalize_field_name(field): column
            for field, column in mapping.items()
        }

        for table in word_doc.tables:

            if len(table.rows) < 2:
                continue

            headers = [
                cell.text.strip()
                for cell in table.rows[0].cells
            ]

            # Fill blank cells using their corresponding headings
            for row in table.rows[1:]:

                for index, cell in enumerate(row.cells):

                    if index >= len(headers):
                        continue

                    header = headers[index]

                    if not header or cell.text.strip():
                        continue

                    normalized_header = normalize_field_name(header)

                    column = normalized_mapping.get(normalized_header)

                    if column and column in employee:

                        value = employee[column]

                        if pd.isna(value):
                            value = ""

                        cell.text = str(value)

        output = io.BytesIO()
        word_doc.save(output)

        return output.getvalue(), "docx"

    if file_type == "pdf":

        reader = PdfReader(io.BytesIO(file_bytes))
        writer = PdfWriter()

        writer.clone_document_from_reader(reader)

        for page in writer.pages:

            writer.update_page_form_field_values(
                page,
                context,
                auto_regenerate=False
            )

        output = io.BytesIO()
        writer.write(output)

        return output.getvalue(), "pdf"

    raise ValueError("Unsupported file format.")
