
# import streamlit as st
# import os

# from ai_engine import identify_employee, map_form_fields
# from form_processor import (
#     read_excel,
#     find_employee,
#     get_form_fields,
#     populate_form
# )

# st.set_page_config(
#     page_title="AI Form Automation",
#     page_icon="📄",
#     layout="wide"
# )

# st.title("AI-Powered Form Automation")
# st.caption("Automatically retrieve records and populate existing forms.")

# st.divider()

# # Upload section
# st.header("1. Upload your files")

# col1, col2 = st.columns(2)

# with col1:
#     excel_file = st.file_uploader(
#         "Upload Employee Excel Sheet",
#         type=["xlsx"]
#     )

# with col2:
#     form_file = st.file_uploader(
#         "Upload Existing Form",
#         type=["docx", "pdf"]
#     )

# if excel_file and form_file:

#     try:
#         df = read_excel(excel_file)
#         file_bytes = form_file.getvalue()

#         file_type = form_file.name.rsplit(".", 1)[-1].lower()

#         st.success("Both files uploaded successfully!")

#         st.subheader("2. Database Preview")

#         st.dataframe(df.head(5), use_container_width=True)

#         id_column = st.selectbox(
#             "Select Employee ID Column",
#             df.columns.tolist()
#         )

#         form_fields = get_form_fields(
#             file_bytes,
#             file_type
#         )

#         st.subheader("3. Form Fields Detected")

#         if not form_fields:
#             st.warning(
#                 "No form placeholders or fillable PDF fields found. "
#                 "Please prepare a template with named fields."
#             )
#         else:
#             st.write(form_fields)

#             st.divider()

#             st.subheader("4. Ask the AI")

#             user_query = st.text_input(
#                 "What information do you need?",
#                 placeholder="Generate the employee form for EMP102"
#             )

#             if st.button("Generate Form", type="primary"):

#                 if not user_query.strip():
#                     st.warning("Please enter a request.")

#                 else:

#                     try:
#                         with st.spinner("Understanding your request..."):

#                             employee_ids = (
#                                 df[id_column]
#                                 .dropna()
#                                 .astype(str)
#                                 .unique()
#                                 .tolist()
#                             )

#                             employee_id = identify_employee(
#                                 user_query,
#                                 employee_ids,
#                                 df.columns.tolist()
#                             )

#                             if employee_id is None:
#                                 raise ValueError(
#                                     "AI could not identify an employee."
#                                 )

#                             # Verify the AI's result against Excel
#                             employee = find_employee(
#                                 df,
#                                 employee_id,
#                                 id_column
#                             )

#                             st.success(
#                                 f"Employee identified: {employee_id}"
#                             )

#                         with st.spinner("Mapping form fields..."):

#                             mapping = map_form_fields(
#                                 form_fields,
#                                 df.columns.tolist()
#                             )

#                             # Validate AI-generated mapping
#                             if not isinstance(mapping, dict):
#                                 raise ValueError("Invalid field mapping.")

#                             for field, column in mapping.items():

#                                 if field not in form_fields:
#                                     raise ValueError(
#                                         f"Unknown form field: {field}"
#                                     )

#                                 if column is not None and column not in df.columns:
#                                     raise ValueError(
#                                         f"Unknown Excel column: {column}"
#                                     )

#                         st.subheader("5. Field Mapping")

#                         st.json(mapping)

#                         missing_fields = [
#                             field for field in form_fields
#                             if not mapping.get(field)
#                         ]

#                         if missing_fields:
#                             st.warning(
#                                 "These fields could not be mapped: "
#                                 + ", ".join(missing_fields)
#                             )

#                         with st.spinner("Populating your form..."):

#                             output, output_type = populate_form(
#                                 file_bytes,
#                                 file_type,
#                                 mapping,
#                                 employee
#                             )

#                         st.success("Your form has been generated!")

#                         st.download_button(
#                             label="Download Completed Form",
#                             data=output,
#                             file_name=f"{employee_id}_completed.{output_type}",
#                             mime=(
#                                 "application/vnd.openxmlformats-officedocument."
#                                 "wordprocessingml.document"
#                                 if output_type == "docx"
#                                 else "application/pdf"
#                             )
#                         )

#                     except Exception as e:
#                         st.error(f"Processing failed: {e}")

#     except Exception as e:
#         st.error(f"File processing error: {e}")

# else:
#     st.info(
#         "Upload an Excel database and an existing form to get started."
#     )


# import streamlit as st

# from ai_engine import identify_employee, map_form_fields
# from form_processor import (
#     read_excel,
#     find_employee,
#     get_form_fields,
#     populate_form
# )


# # --------------------------------------------------
# # PAGE CONFIGURATION
# # --------------------------------------------------

# st.set_page_config(
#     page_title="AI Form Automation",
#     page_icon="📄",
#     layout="wide"
# )

# st.title("AI-Powered Form Automation")
# st.caption(
#     "Retrieve employee information using natural language "
#     "and automatically populate existing forms."
# )

# st.divider()


# # --------------------------------------------------
# # FILE UPLOAD
# # --------------------------------------------------

# st.header("1. Upload your files")

# col1, col2 = st.columns(2)

# with col1:
#     excel_file = st.file_uploader(
#         "Upload Employee Excel Sheet",
#         type=["xlsx"]
#     )

# with col2:
#     form_file = st.file_uploader(
#         "Upload Existing Form",
#         type=["docx", "pdf"]
#     )


# # --------------------------------------------------
# # PROCESS UPLOADED FILES
# # --------------------------------------------------

# if excel_file and form_file:

#     try:

#         df = read_excel(excel_file)

#         file_bytes = form_file.getvalue()

#         file_type = form_file.name.rsplit(".", 1)[-1].lower()

#         st.success("Both files uploaded successfully!")

#         # ------------------------------------------
#         # DATABASE PREVIEW
#         # ------------------------------------------

#         st.header("2. Employee Database")

#         st.dataframe(
#             df.head(10),
#             use_container_width=True
#         )

#         id_column = st.selectbox(
#             "Select Employee ID Column",
#             df.columns.tolist()
#         )

#         # ------------------------------------------
#         # FORM FIELD DETECTION
#         # ------------------------------------------

#         st.header("3. Form Fields Detected")

#         form_fields = get_form_fields(
#             file_bytes,
#             file_type
#         )

#         if not form_fields:

#             st.warning(
#                 "No form placeholders or fillable PDF fields found. "
#                 "Please upload a supported form template."
#             )

#         else:

#             st.write(form_fields)

#             st.divider()

#             # --------------------------------------
#             # NATURAL LANGUAGE QUERY
#             # --------------------------------------

#             st.header("4. Ask the AI")

#             user_query = st.text_input(
#                 "What information do you need?",
#                 placeholder="Generate the employee form for EMP102"
#             )

#             if st.button("Generate Form", type="primary"):

#                 if not user_query.strip():

#                     st.warning("Please enter a request.")

#                 else:

#                     try:

#                         # ----------------------------------
#                         # STEP 1: IDENTIFY EMPLOYEE
#                         # ----------------------------------

#                         with st.spinner("Identifying employee..."):

#                             employee_ids = (
#                                 df[id_column]
#                                 .dropna()
#                                 .astype(str)
#                                 .str.strip()
#                                 .unique()
#                                 .tolist()
#                             )

#                             query = user_query.lower()

#                             employee_id = None

#                             # First: Search exact employee ID

#                             for emp_id in employee_ids:

#                                 if emp_id.lower() in query:

#                                     employee_id = emp_id
#                                     break

#                             # Second: Search employee name

#                             if employee_id is None:

#                                 name_column = next(
#                                     (
#                                         col for col in df.columns
#                                         if str(col).strip().lower()
#                                         in [
#                                             "name",
#                                             "employee name",
#                                             "full name"
#                                         ]
#                                     ),
#                                     None
#                                 )

#                                 if name_column:

#                                     full_name_matches = []

#                                     # Check complete names first
#                                     for _, row in df.iterrows():

#                                         name = str(
#                                             row[name_column]
#                                         ).strip()

#                                         if (
#                                             name.lower() != "nan"
#                                             and name.lower() in query
#                                         ):

#                                             full_name_matches.append(
#                                                 str(row[id_column]).strip()
#                                             )

#                                     if len(full_name_matches) == 1:

#                                         employee_id = (
#                                             full_name_matches[0]
#                                         )

#                                     elif len(full_name_matches) > 1:

#                                         raise ValueError(
#                                             "Multiple employees matched. "
#                                             "Please provide their employee ID."
#                                         )

#                                     # Check individual name parts
#                                     if employee_id is None:

#                                         query_words = set(
#                                             query.split()
#                                         )

#                                         name_matches = []

#                                         for _, row in df.iterrows():

#                                             name = str(
#                                                 row[name_column]
#                                             ).strip()

#                                             if not name or name.lower() == "nan":
#                                                 continue

#                                             name_parts = (
#                                                 name.lower().split()
#                                             )

#                                             if any(
#                                                 len(part) >= 3
#                                                 and part in query_words
#                                                 for part in name_parts
#                                             ):

#                                                 name_matches.append(
#                                                     str(row[id_column]).strip()
#                                                 )

#                                         name_matches = list(
#                                             set(name_matches)
#                                         )

#                                         if len(name_matches) == 1:

#                                             employee_id = (
#                                                 name_matches[0]
#                                             )

#                                         elif len(name_matches) > 1:

#                                             raise ValueError(
#                                                 "Multiple employees matched. "
#                                                 "Please provide the full name "
#                                                 "or employee ID."
#                                             )

#                             # Third: Gemini fallback

#                             if employee_id is None:

#                                 employee_id = identify_employee(
#                                     user_query,
#                                     employee_ids,
#                                     df.columns.tolist()
#                                 )

#                             if employee_id is None:

#                                 raise ValueError(
#                                     "Could not identify the requested employee."
#                                 )

#                             # Verify AI result against Excel IDs

#                             verified_ids = {
#                                 emp.lower(): emp
#                                 for emp in employee_ids
#                             }

#                             employee_id = verified_ids.get(
#                                 str(employee_id).strip().lower()
#                             )

#                             if employee_id is None:

#                                 raise ValueError(
#                                     "The identified employee ID "
#                                     "does not exist in Excel."
#                                 )

#                             # Retrieve actual employee record

#                             employee = find_employee(
#                                 df,
#                                 employee_id,
#                                 id_column
#                             )

#                             st.success(
#                                 f"Employee identified: {employee_id}"
#                             )

#                         # ----------------------------------
#                         # STEP 2: MAP FORM FIELDS
#                         # ----------------------------------

#                         with st.spinner("Mapping form fields..."):

#                             mapping = map_form_fields(
#                                 form_fields,
#                                 df.columns.tolist()
#                             )

#                             if not isinstance(mapping, dict):

#                                 raise ValueError(
#                                     "Invalid field mapping returned by AI."
#                                 )

#                             # Validate mappings

#                             for field, column in mapping.items():

#                                 if field not in form_fields:

#                                     raise ValueError(
#                                         f"Unknown form field: {field}"
#                                     )

#                                 if (
#                                     column is not None
#                                     and column not in df.columns
#                                 ):

#                                     raise ValueError(
#                                         f"Unknown Excel column: {column}"
#                                     )

#                         # ----------------------------------
#                         # STEP 3: DISPLAY FIELD MAPPING
#                         # ----------------------------------

#                         st.header("5. Field Mapping")

#                         st.json(mapping)

#                         missing_fields = [
#                             field
#                             for field in form_fields
#                             if not mapping.get(field)
#                         ]

#                         if missing_fields:

#                             st.warning(
#                                 "Fields without matching Excel columns: "
#                                 + ", ".join(missing_fields)
#                             )

#                         # ----------------------------------
#                         # STEP 4: POPULATE FORM
#                         # ----------------------------------

#                         with st.spinner("Populating the form..."):

#                             output, output_type = populate_form(
#                                 file_bytes,
#                                 file_type,
#                                 mapping,
#                                 employee
#                             )

#                         # ----------------------------------
#                         # STEP 5: DOWNLOAD
#                         # ----------------------------------

#                         st.success(
#                             "Employee form generated successfully!"
#                         )

#                         st.header("6. Download Completed Form")

#                         mime_type = (
#                             "application/vnd.openxmlformats-officedocument."
#                             "wordprocessingml.document"
#                             if output_type == "docx"
#                             else "application/pdf"
#                         )

#                         st.download_button(
#                             label="Download Completed Form",
#                             data=output,
#                             file_name=(
#                                 f"{employee_id}_completed.{output_type}"
#                             ),
#                             mime=mime_type
#                         )

#                     except Exception as e:

#                         st.error(
#                             f"Processing failed: {e}"
#                         )

#     except Exception as e:

#         st.error(
#             f"File processing error: {e}"
#         )

# else:

#     st.info(
#         "Upload an Excel database and an existing form to get started."
#     )



# import streamlit as st
# import pandas as pd

# from ai_engine import identify_employee, map_form_fields
# from form_processor import (
#     read_excel,
#     find_employee,
#     get_form_fields,
#     populate_form
# )


# # =====================================================
# # PAGE CONFIGURATION
# # =====================================================

# st.set_page_config(
#     page_title="FormFlow | AI Automation",
#     page_icon="📄",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )


# # =====================================================
# # CUSTOM CSS
# # =====================================================

# st.markdown("""
# <style>

# /* Main application */
# .stApp {
#     background: #f4f6fb;
#     color: #17233c;
# }

# /* Remove unnecessary top spacing */
# .block-container {
#     padding-top: 2rem;
#     padding-bottom: 3rem;
#     max-width: 1450px;
# }

# /* Sidebar */
# [data-testid="stSidebar"] {
#     background: #14213d;
#     border-right: 1px solid #263653;
# }

# [data-testid="stSidebar"] * {
#     color: #e9efff !important;
# }

# [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
#     color: #aebbd3 !important;
# }

# /* Headings */
# h1, h2, h3 {
#     color: #17233c !important;
#     letter-spacing: -0.5px;
# }

# h1 {
#     font-weight: 750 !important;
#     font-size: 2.15rem !important;
# }

# h2 {
#     font-size: 1.35rem !important;
#     font-weight: 700 !important;
# }

# h3 {
#     font-size: 1.05rem !important;
#     font-weight: 650 !important;
# }

# /* Paragraphs */
# p, label {
#     color: #53627a;
# }

# /* Cards */
# [data-testid="stVerticalBlockBorderWrapper"] {
#     background: #ffffff;
#     border: 1px solid #e5eaf2;
#     border-radius: 13px;
#     padding: 10px;
# }

# /* Buttons */
# .stButton > button {
#     background: #315efb;
#     color: white !important;
#     border: none;
#     border-radius: 8px;
#     padding: 0.65rem 1.4rem;
#     font-weight: 600;
#     min-height: 43px;
#     transition: 0.2s ease;
# }

# .stButton > button:hover {
#     background: #244bd1;
#     border: none;
#     color: white !important;
# }

# /* Download button */
# .stDownloadButton > button {
#     background: #14213d;
#     color: white !important;
#     border: none;
#     border-radius: 8px;
#     font-weight: 600;
#     min-height: 45px;
# }

# .stDownloadButton > button:hover {
#     background: #263653;
#     color: white !important;
# }

# /* File uploader */
# [data-testid="stFileUploader"] {
#     background: #f8faff;
#     border: 1px dashed #b9c8e6;
#     border-radius: 10px;
#     padding: 12px;
# }

# /* Input fields */
# .stTextInput input {
#     border-radius: 8px;
#     border: 1px solid #dce3ef;
#     min-height: 45px;
#     background: #ffffff;
#     color: #17233c;
# }

# /* Select box */
# .stSelectbox div[data-baseweb="select"] {
#     border-radius: 8px;
# }

# /* Dataframe */
# [data-testid="stDataFrame"] {
#     border: 1px solid #e5eaf2;
#     border-radius: 10px;
# }

# /* Metrics */
# [data-testid="stMetric"] {
#     background: #ffffff;
#     border: 1px solid #e5eaf2;
#     border-radius: 11px;
#     padding: 16px;
# }

# /* Dividers */
# hr {
#     border-color: #e6eaf2;
# }

# /* Status boxes */
# [data-testid="stAlert"] {
#     border-radius: 9px;
# }

# /* Footer */
# .footer {
#     color: #8793a8;
#     text-align: center;
#     font-size: 12px;
#     padding: 25px 0 5px 0;
# }

# </style>
# """, unsafe_allow_html=True)


# # =====================================================
# # SIDEBAR
# # =====================================================

# with st.sidebar:

#     st.markdown("""
#     <div style="padding:12px 4px 28px 4px;">

#         <div style="
#             display:flex;
#             align-items:center;
#             gap:12px;
#             margin-bottom:8px;
#         ">
#             <div style="
#                 background:#315efb;
#                 width:43px;
#                 height:43px;
#                 border-radius:11px;
#                 display:flex;
#                 align-items:center;
#                 justify-content:center;
#                 font-size:23px;
#             ">📄</div>

#             <div>
#                 <div style="
#                     font-size:20px;
#                     font-weight:750;
#                     color:white;
#                 ">FormFlow AI</div>

#                 <div style="
#                     font-size:11px;
#                     color:#aebbd3;
#                     letter-spacing:1px;
#                 ">INTELLIGENT AUTOMATION</div>
#             </div>
#         </div>

#     </div>
#     """, unsafe_allow_html=True)

#     st.divider()

#     st.markdown("### WORKSPACE")

#     st.markdown("""
#     <div style="
#         background:#263653;
#         padding:12px;
#         border-radius:9px;
#         border-left:3px solid #6387ff;
#         margin-bottom:10px;
#     ">
#         <span style="font-size:14px;">▣ &nbsp; Form Automation</span>
#         <div style="
#             font-size:11px;
#             color:#b8c7e2;
#             padding:7px 0 0 25px;
#         ">Employee Information</div>
#     </div>
#     """, unsafe_allow_html=True)

#     st.divider()

#     st.markdown("### SYSTEM INFORMATION")

#     st.markdown("""
#     <div style="font-size:13px;line-height:2.1;">
#         <div>● &nbsp; Excel Processing</div>
#         <div>● &nbsp; AI Query Understanding</div>
#         <div>● &nbsp; Intelligent Field Mapping</div>
#         <div>● &nbsp; Document Generation</div>
#     </div>
#     """, unsafe_allow_html=True)

#     st.divider()

#     st.markdown("""
#     <div style="
#         background:#1e304e;
#         padding:13px;
#         border-radius:9px;
#         margin-top:20px;
#     ">
#         <div style="font-size:12px;font-weight:700;">
#             AI AUTOMATION ENGINE
#         </div>
#         <div style="
#             font-size:11px;
#             color:#aebbd3;
#             margin-top:5px;
#         ">
#             Powered by Python, Pandas and Gemini AI
#         </div>
#     </div>
#     """, unsafe_allow_html=True)


# # =====================================================
# # HEADER
# # =====================================================

# st.markdown("""
# <div style="margin-bottom:25px;">

#     <div style="
#         color:#315efb;
#         font-size:12px;
#         font-weight:750;
#         letter-spacing:1.5px;
#         margin-bottom:8px;
#     ">
#         INTELLIGENT DOCUMENT WORKSPACE
#     </div>

#     <div style="
#         font-size:34px;
#         font-weight:800;
#         color:#17233c;
#         letter-spacing:-1px;
#     ">
#         AI Form Automation
#     </div>

#     <div style="
#         font-size:15px;
#         color:#758198;
#         margin-top:8px;
#     ">
#         Transform employee records into completed documents
#         using intelligent data retrieval and automated form filling.
#     </div>

# </div>
# """, unsafe_allow_html=True)


# # =====================================================
# # HELPER: IDENTIFY EMPLOYEE
# # =====================================================

# def get_employee_id(user_query, df, id_column):

#     employee_ids = (
#         df[id_column]
#         .dropna()
#         .astype(str)
#         .str.strip()
#         .unique()
#         .tolist()
#     )

#     query = user_query.lower()

#     # First: Exact employee ID matching

#     for emp_id in employee_ids:

#         if emp_id.lower() in query:
#             return emp_id

#     # Second: Employee name matching

#     name_column = next(
#         (
#             col for col in df.columns
#             if str(col).strip().lower() in [
#                 "name",
#                 "employee name",
#                 "full name"
#             ]
#         ),
#         None
#     )

#     if name_column:

#         full_name_matches = []

#         for _, row in df.iterrows():

#             name = str(row[name_column]).strip()

#             if name.lower() == "nan":
#                 continue

#             if name.lower() in query:

#                 full_name_matches.append(
#                     str(row[id_column]).strip()
#                 )

#         if len(full_name_matches) == 1:
#             return full_name_matches[0]

#         if len(full_name_matches) > 1:
#             raise ValueError(
#                 "Multiple employees matched. Use their employee ID."
#             )

#         # Match individual name parts

#         query_words = set(query.split())
#         name_matches = []

#         for _, row in df.iterrows():

#             name = str(row[name_column]).strip()

#             if not name or name.lower() == "nan":
#                 continue

#             parts = name.lower().split()

#             if any(
#                 len(part) >= 3 and part in query_words
#                 for part in parts
#             ):

#                 name_matches.append(
#                     str(row[id_column]).strip()
#                 )

#         name_matches = list(set(name_matches))

#         if len(name_matches) == 1:
#             return name_matches[0]

#         if len(name_matches) > 1:
#             raise ValueError(
#                 "Multiple employees matched. Please provide "
#                 "the full name or employee ID."
#             )

#     # Third: Gemini fallback

#     employee_id = identify_employee(
#         user_query,
#         employee_ids,
#         df.columns.tolist()
#     )

#     if employee_id is None:
#         raise ValueError(
#             "Could not identify the requested employee."
#         )

#     verified_ids = {
#         emp.lower(): emp
#         for emp in employee_ids
#     }

#     employee_id = verified_ids.get(
#         str(employee_id).strip().lower()
#     )

#     if employee_id is None:
#         raise ValueError(
#             "The identified employee does not exist in Excel."
#         )

#     return employee_id


# # =====================================================
# # UPLOAD SECTION
# # =====================================================

# st.markdown("## 01. Upload your documents")

# st.caption(
#     "Provide the employee database and the existing form template."
# )

# upload_col1, upload_col2 = st.columns(2, gap="large")

# with upload_col1:

#     with st.container(border=True):

#         st.markdown("### 📊 Employee Database")

#         st.caption(
#             "Upload your Excel workbook containing employee records."
#         )

#         excel_file = st.file_uploader(
#             "Choose Excel file",
#             type=["xlsx"],
#             key="excel_upload"
#         )

#         if excel_file:
#             st.success("Excel file uploaded successfully")


# with upload_col2:

#     with st.container(border=True):

#         st.markdown("### 📄 Form Template")

#         st.caption(
#             "Upload the existing Word document or fillable PDF."
#         )

#         form_file = st.file_uploader(
#             "Choose form template",
#             type=["docx", "pdf"],
#             key="form_upload"
#         )

#         if form_file:
#             st.success("Form template uploaded successfully")


# # =====================================================
# # MAIN WORKFLOW
# # =====================================================

# if excel_file and form_file:

#     try:

#         df = read_excel(excel_file)

#         file_bytes = form_file.getvalue()

#         file_type = form_file.name.rsplit(".", 1)[-1].lower()

#         form_fields = get_form_fields(
#             file_bytes,
#             file_type
#         )

#         st.divider()

#         # ---------------------------------------------
#         # DATABASE OVERVIEW
#         # ---------------------------------------------

#         st.markdown("## 02. Database Overview")

#         metric1, metric2, metric3 = st.columns(3)

#         with metric1:
#             st.metric(
#                 "Total Employees",
#                 len(df)
#             )

#         with metric2:
#             st.metric(
#                 "Available Fields",
#                 len(df.columns)
#             )

#         with metric3:
#             st.metric(
#                 "Form Fields Detected",
#                 len(form_fields)
#             )

#         with st.expander("View employee database", expanded=False):

#             st.dataframe(
#                 df,
#                 use_container_width=True,
#                 hide_index=True
#             )

#         # ---------------------------------------------
#         # FORM FIELD OVERVIEW
#         # ---------------------------------------------

#         st.markdown("## 03. Form Template Analysis")

#         with st.container(border=True):

#             st.markdown("### Detected form placeholders")

#             if form_fields:

#                 field_cols = st.columns(3)

#                 for index, field in enumerate(form_fields):

#                     with field_cols[index % 3]:

#                         st.markdown(
#                             f"""
#                             <div style="
#                                 background:#f1f5ff;
#                                 color:#315efb;
#                                 border:1px solid #dce5ff;
#                                 border-radius:7px;
#                                 padding:9px 12px;
#                                 margin:5px 0;
#                                 font-size:13px;
#                                 font-weight:600;
#                             ">
#                                 {field}
#                             </div>
#                             """,
#                             unsafe_allow_html=True
#                         )

#             else:

#                 st.warning(
#                     "No named placeholders or fillable PDF fields "
#                     "were detected in the uploaded form."
#                 )

#         # ---------------------------------------------
#         # QUERY SECTION
#         # ---------------------------------------------

#         st.divider()

#         st.markdown("## 04. Intelligent Form Generation")

#         st.caption(
#             "Describe which employee's information you want to "
#             "populate into the uploaded form."
#         )

#         with st.container(border=True):

#             st.markdown("### 💬 Ask FormFlow AI")

#             id_column = st.selectbox(
#                 "Employee identification column",
#                 df.columns.tolist(),
#                 index=(
#                     df.columns.tolist().index("Employee ID")
#                     if "Employee ID" in df.columns
#                     else 0
#                 )
#             )

#             user_query = st.text_input(
#                 "Enter your request",
#                 placeholder=(
#                     "Example: Generate the employee form for EMP102"
#                 ),
#                 label_visibility="collapsed"
#             )

#             st.caption(
#                 "Example: Generate the employee form for Priya Nair."
#             )

#             generate = st.button(
#                 "✦  Generate Employee Form",
#                 type="primary",
#                 use_container_width=True
#             )

#         # ---------------------------------------------
#         # GENERATION PROCESS
#         # ---------------------------------------------

#         if generate:

#             if not user_query.strip():

#                 st.warning("Please enter an employee request.")

#             elif not form_fields:

#                 st.error(
#                     "The uploaded form has no supported fields. "
#                     "Please upload a supported template."
#                 )

#             else:

#                 try:

#                     # STEP 1: IDENTIFY EMPLOYEE

#                     with st.spinner(
#                         "Identifying the requested employee..."
#                     ):

#                         employee_id = get_employee_id(
#                             user_query,
#                             df,
#                             id_column
#                         )

#                         employee = find_employee(
#                             df,
#                             employee_id,
#                             id_column
#                         )

#                     st.success(
#                         f"Employee successfully identified: {employee_id}"
#                     )

#                     # STEP 2: FIELD MAPPING

#                     with st.spinner(
#                         "AI is mapping the form fields..."
#                     ):

#                         mapping = map_form_fields(
#                             form_fields,
#                             df.columns.tolist()
#                         )

#                         if not isinstance(mapping, dict):
#                             raise ValueError(
#                                 "Invalid mapping returned by AI."
#                             )

#                         for field, column in mapping.items():

#                             if field not in form_fields:
#                                 raise ValueError(
#                                     f"Unknown form field: {field}"
#                                 )

#                             if (
#                                 column is not None
#                                 and column not in df.columns
#                             ):
#                                 raise ValueError(
#                                     f"Unknown Excel column: {column}"
#                                 )

#                     # STEP 3: FIELD MAPPING RESULTS

#                     st.divider()

#                     st.markdown("## 05. AI Field Mapping Results")

#                     mapping_rows = []

#                     for field in form_fields:

#                         column = mapping.get(field)

#                         value = ""

#                         if column and column in employee:

#                             raw_value = employee[column]

#                             if pd.notna(raw_value):
#                                 value = str(raw_value)

#                         mapping_rows.append({
#                             "Form Field": field,
#                             "Excel Column": column or "Not mapped",
#                             "Retrieved Value": value or "Not available"
#                         })

#                     mapping_df = pd.DataFrame(mapping_rows)

#                     st.dataframe(
#                         mapping_df,
#                         use_container_width=True,
#                         hide_index=True
#                     )

#                     missing_fields = [
#                         field
#                         for field in form_fields
#                         if not mapping.get(field)
#                     ]

#                     if missing_fields:

#                         st.warning(
#                             "Some fields could not be mapped: "
#                             + ", ".join(missing_fields)
#                         )

#                     # STEP 4: POPULATE DOCUMENT

#                     with st.spinner(
#                         "Generating the completed employee form..."
#                     ):

#                         output, output_type = populate_form(
#                             file_bytes,
#                             file_type,
#                             mapping,
#                             employee
#                         )

#                     # STEP 5: DOWNLOAD

#                     st.divider()

#                     st.markdown("## 06. Generated Document")

#                     st.success(
#                         "Your employee form has been generated successfully."
#                     )

#                     result_col1, result_col2 = st.columns(2)

#                     with result_col1:

#                         st.markdown(
#                             f"""
#                             <div style="
#                                 background:#ffffff;
#                                 border:1px solid #e5eaf2;
#                                 padding:16px;
#                                 border-radius:10px;
#                             ">
#                                 <div style="
#                                     font-size:12px;
#                                     color:#8290a8;
#                                 ">EMPLOYEE ID</div>

#                                 <div style="
#                                     font-size:20px;
#                                     font-weight:750;
#                                     color:#17233c;
#                                     margin-top:5px;
#                                 ">{employee_id}</div>
#                             </div>
#                             """,
#                             unsafe_allow_html=True
#                         )

#                     with result_col2:

#                         st.markdown(
#                             f"""
#                             <div style="
#                                 background:#ffffff;
#                                 border:1px solid #e5eaf2;
#                                 padding:16px;
#                                 border-radius:10px;
#                             ">
#                                 <div style="
#                                     font-size:12px;
#                                     color:#8290a8;
#                                 ">DOCUMENT STATUS</div>

#                                 <div style="
#                                     font-size:20px;
#                                     font-weight:750;
#                                     color:#16845b;
#                                     margin-top:5px;
#                                 ">Ready</div>
#                             </div>
#                             """,
#                             unsafe_allow_html=True
#                         )

#                     mime_type = (
#                         "application/vnd.openxmlformats-officedocument."
#                         "wordprocessingml.document"
#                         if output_type == "docx"
#                         else "application/pdf"
#                     )

#                     st.download_button(
#                         label="⬇  Download Completed Form",
#                         data=output,
#                         file_name=(
#                             f"{employee_id}_completed.{output_type}"
#                         ),
#                         mime=mime_type,
#                         use_container_width=True
#                     )

                
#                 except Exception as e:

#                     st.error(
#                         f"Form generation failed: {e}"
#                     )

#     except Exception as e:

#         st.error(
#             f"File processing failed: {e}"
#         )

# else:

#     st.divider()

#     st.markdown("## Ready to automate your documents?")

#     st.info(
#         "Upload both an Excel employee database and an existing "
#         "form template to begin."
#     )

# # =====================================================
# # FOOTER
# # =====================================================

# st.markdown("""
# <div class="footer">
#     FormFlow AI &nbsp; | &nbsp;
#     Intelligent Document Automation
#     <br>
#     Powered by Python, Pandas and Generative AI
# </div>
# """, unsafe_allow_html=True)








import streamlit as st
import pandas as pd
import re

from ai_engine import identify_employee, map_form_fields

from form_processor import (
    read_excel,
    find_employee,
    get_form_fields,
    populate_form
)


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="FormFlow AI | Document Automation",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 2. CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background-color: #14213d;
}

[data-testid="stSidebar"] * {
    color: #eef3ff;
}

[data-testid="stSidebar"] .stMarkdown p {
    color: #b8c6df;
}

h1, h2, h3 {
    color: #172b4d !important;
}

h1 {
    font-size: 2.1rem !important;
    font-weight: 750 !important;
}

h2 {
    font-size: 1.35rem !important;
    font-weight: 700 !important;
}

h3 {
    font-size: 1.05rem !important;
    font-weight: 650 !important;
}

.stApp p,
.stApp label {
    color: #chocolate;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff;
    border: 1px solid #e4eaf3;
    border-radius: 12px;
}

.stButton > button {
    background-color: #315efb;
    color: white !important;
    border: none;
    border-radius: 8px;
    min-height: 44px;
    font-weight: 650;
}

.stButton > button:hover {
    background-color: #244bd1;
    color: white !important;
}

.stDownloadButton > button {
    background-color: #14213d;
    color: white;
    border-radius: 8px;
    border: none;
    min-height: 46px;
    font-weight: 650;
}

.stDownloadButton > button:hover {
    background-color: #263b60;
    color: black !important;
}

.stTextInput input {
    background-color: #ffffff;
    color: #172b4d;
    border: 1px solid #dce3ee;
    border-radius: 8px;
    min-height: 43px;
}

[data-testid="stFileUploader"] {
    background-color: #f8faff;
    border: 1px dashed #b9c8e6;
    border-radius: 10px;
    padding: 12px;
}

[data-testid="stMetric"] {
    background-color: #ffffff;
    border: 1px solid #e4eaf3;
    padding: 16px;
    border-radius: 11px;
}

[data-testid="stMetricLabel"] {
    color: #687891 !important;
}

[data-testid="stMetricValue"] {
    color: #172b4d !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #e4eaf3;
    border-radius: 9px;
}

[data-testid="stAlert"] {
    border-radius: 9px;
}

hr {
    border-color: #e5eaf2;
}

.footer {
    text-align: center;
    color: #8592a7;
    font-size: 12px;
    padding: 30px 0 10px 0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("# 📄 FormFlow AI")

    st.caption("INTELLIGENT DOCUMENT AUTOMATION")

    st.divider()

    st.markdown("### WORKSPACE")

    st.markdown("▣  Employee Form Automation")
    st.markdown("▣  Document Generation")
    st.markdown("▣  Data Management")

    st.divider()

    st.markdown("### SYSTEM CAPABILITIES")

    st.markdown("""
    - 📊 Excel Data Processing
    - ✨ AI Query Understanding
    - 🔗 Intelligent Field Mapping
    - 📄 Automated Form Filling
    - ⬇️ Document Generation
    """)

    st.divider()

    # st.markdown("### TECHNOLOGY")

    # st.caption("Python · Streamlit · Pandas · Gemini AI")

    # st.markdown("---")

    # st.caption("FormFlow AI | Version 1.0")


# ==========================================================
# 4. MAIN HEADER
# ==========================================================

# st.markdown(
#     "<span style='color:#315efb; font-weight:700; "
#     "font-size:12px; letter-spacing:2px;'>"
#     "INTELLIGENT DOCUMENT WORKSPACE</span>",
#     unsafe_allow_html=True
# )

st.title("AI Form Automation")

st.markdown(
    "Retrieve employee information using natural language "
    "and automatically populate existing document templates."
)

st.divider()


# ==========================================================
# 5. EMPLOYEE IDENTIFICATION FUNCTION
# ==========================================================

def get_employee_id(user_query, df, id_column):

    employee_ids = (
        df[id_column]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
        .tolist()
    )

    query = user_query.strip().lower()

    # STEP 1: Exact employee ID matching

    for emp_id in employee_ids:

        if re.search(
            r"(?<!\w)" + re.escape(emp_id.lower()) + r"(?!\w)",
            query
        ):
            return emp_id

    # STEP 2: Employee name matching

    name_column = next(
        (
            col for col in df.columns
            if str(col).strip().lower() in [
                "name",
                "employee name",
                "full name"
            ]
        ),
        None
    )

    if name_column:

        full_name_matches = []

        for _, row in df.iterrows():

            name = str(row[name_column]).strip()

            if name.lower() == "nan":
                continue

            if name.lower() in query:

                full_name_matches.append(
                    str(row[id_column]).strip()
                )

        full_name_matches = list(set(full_name_matches))

        if len(full_name_matches) == 1:
            return full_name_matches[0]

        if len(full_name_matches) > 1:

            raise ValueError(
                "Multiple employees matched. "
                "Please provide the employee ID."
            )

        # Match individual name parts

        query_words = set(query.split())

        name_matches = []

        for _, row in df.iterrows():

            name = str(row[name_column]).strip()

            if not name or name.lower() == "nan":
                continue

            name_parts = name.lower().split()

            if any(
                len(part) >= 3 and part in query_words
                for part in name_parts
            ):

                name_matches.append(
                    str(row[id_column]).strip()
                )

        name_matches = list(set(name_matches))

        if len(name_matches) == 1:
            return name_matches[0]

        if len(name_matches) > 1:

            raise ValueError(
                "Multiple employees matched. "
                "Please provide the complete name or ID."
            )

    # STEP 3: Gemini AI fallback

    employee_id = identify_employee(
        user_query,
        employee_ids,
        df.columns.tolist()
    )

    if employee_id is None:

        raise ValueError(
            "Could not identify the requested employee."
        )

    # STEP 4: Validate AI-generated employee ID

    verified_ids = {
        emp.lower(): emp
        for emp in employee_ids
    }

    employee_id = verified_ids.get(
        str(employee_id).strip().lower()
    )

    if employee_id is None:

        raise ValueError(
            "The identified employee ID does not exist "
            "in the uploaded Excel database."
        )

    return employee_id


# ==========================================================
# 6. FILE UPLOAD SECTION
# ==========================================================

st.header("01  |  Upload Documents")

st.caption(
    "Upload the employee database and the existing form "
    "that needs to be completed."
)

upload_col1, upload_col2 = st.columns(2, gap="large")

with upload_col1:

    with st.container(border=True):

        st.markdown("### 📊 Employee Database")

        st.caption(
            "Excel workbook containing employee information."
        )

        excel_file = st.file_uploader(
            "Upload Excel workbook",
            type=["xlsx"],
            key="excel_upload"
        )

        if excel_file:
            st.success(f"Uploaded: {excel_file.name}")


with upload_col2:

    with st.container(border=True):

        st.markdown("### 📄 Existing Form Template")

        st.caption(
            "Upload the Word document or fillable PDF."
        )

        form_file = st.file_uploader(
            "Upload form template",
            type=["docx", "pdf"],
            key="form_upload"
        )

        if form_file:
            st.success(f"Uploaded: {form_file.name}")


# ==========================================================
# 7. PROCESS UPLOADED FILES
# ==========================================================

if excel_file and form_file:

    try:

        df = read_excel(excel_file)

        if df.empty:
            raise ValueError(
                "The uploaded Excel database is empty."
            )

        if len(df.columns) == 0:
            raise ValueError(
                "No columns were found in the Excel database."
            )

        file_bytes = form_file.getvalue()

        file_type = form_file.name.rsplit(".", 1)[-1].lower()

        # Detect form fields

        form_fields = get_form_fields(
            file_bytes,
            file_type
        )

        st.divider()

        # --------------------------------------------------
        # DATABASE OVERVIEW
        # --------------------------------------------------

        st.header("02  |  Employee Database")

        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric("Total Employees", len(df))

        with metric2:
            st.metric("Database Columns", len(df.columns))

        with metric3:
            st.metric("Detected Form Fields", len(form_fields))

        with st.expander(
            "View uploaded employee records",
            expanded=False
        ):

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        # --------------------------------------------------
        # FORM FIELD ANALYSIS
        # --------------------------------------------------

        st.divider()

        st.header("03  |  Form Template Analysis")

        with st.container(border=True):

            st.markdown("### Detected Form Fields")

            if form_fields:

                field_columns = st.columns(3)

                for index, field in enumerate(form_fields):

                    with field_columns[index % 3]:

                        st.markdown(f"🔹 **{field}**")

            else:

                st.warning(
                    "No named placeholders or fillable PDF "
                    "fields were detected. Please upload a "
                    "supported form template."
                )

        # --------------------------------------------------
        # AI QUERY SECTION
        # --------------------------------------------------

        st.divider()

        st.header("04  |  Intelligent Form Generation")

        st.caption(
            "Ask for the details of one employee at a time."
        )

        # Automatically identify employee ID column

        default_id_index = 0

        for index, column in enumerate(df.columns):

            if str(column).strip().lower() in [
                "employee id",
                "employee_id",
                "emp id",
                "emp_id"
            ]:

                default_id_index = index
                break

        with st.container(border=True):

            st.markdown("### ✨ Ask FormFlow AI")

            st.markdown(
                "Enter the employee name or employee ID "
                "to generate their form."
            )

            id_column = st.selectbox(
                "Employee ID Column",
                options=df.columns.tolist(),
                index=default_id_index
            )

            user_query = st.text_input(
                "Your request",
                placeholder="Generate employee form for EMP102",
                key="employee_query"
            )

            st.caption(
                "Example: Generate the employee form for Amit Verma."
            )

            generate = st.button(
                "✦  Generate Employee Form",
                type="primary",
                use_container_width=True
            )

        # --------------------------------------------------
        # GENERATION WORKFLOW
        # --------------------------------------------------

        if generate:

            if not user_query.strip():

                st.warning(
                    "Please enter an employee name or ID."
                )

            elif not form_fields:

                st.error(
                    "Cannot generate the form because no "
                    "supported form fields were detected."
                )

            elif df[id_column].dropna().empty:

                st.error(
                    "The selected Employee ID column contains "
                    "no valid employee IDs."
                )

            else:

                try:

                    st.divider()

                    st.header("05  |  Processing Results")

                    # --------------------------------------
                    # STEP 1: IDENTIFY EMPLOYEE
                    # --------------------------------------

                    with st.spinner(
                        "Identifying employee..."
                    ):

                        employee_id = get_employee_id(
                            user_query,
                            df,
                            id_column
                        )

                        employee = find_employee(
                            df,
                            employee_id,
                            id_column
                        )

                    if employee is None:
                        raise ValueError(
                            "Employee record could not be retrieved."
                        )

                    st.success(
                        f"Employee identified successfully: "
                        f"{employee_id}"
                    )

                    # --------------------------------------
                    # STEP 2: MAP FORM FIELDS
                    # --------------------------------------

                    with st.spinner(
                        "Mapping form fields to Excel columns..."
                    ):

                        mapping = map_form_fields(
                            form_fields,
                            df.columns.tolist()
                        )

                        if not isinstance(mapping, dict):

                            raise ValueError(
                                "Invalid field mapping returned by AI."
                            )

                        # Validate AI mapping

                        for field, column in mapping.items():

                            if field not in form_fields:

                                raise ValueError(
                                    f"Unknown form field: {field}"
                                )

                            if (
                                column is not None
                                and column not in df.columns
                            ):

                                raise ValueError(
                                    f"Unknown Excel column: {column}"
                                )

                    # --------------------------------------
                    # STEP 3: DISPLAY FIELD MAPPING
                    # --------------------------------------

                    st.markdown("### Field Mapping Preview")

                    mapping_rows = []

                    for field in form_fields:

                        column = mapping.get(field)

                        value = "Not available"

                        if column and column in employee:

                            raw_value = employee[column]

                            if pd.notna(raw_value):
                                value = str(raw_value)

                        mapping_rows.append({
                            "Form Field": field,
                            "Excel Column": (
                                column if column else "Not mapped"
                            ),
                            "Retrieved Value": value
                        })

                    mapping_df = pd.DataFrame(mapping_rows)

                    st.dataframe(
                        mapping_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    missing_fields = [
                        field
                        for field in form_fields
                        if not mapping.get(field)
                    ]

                    if missing_fields:

                        st.warning(
                            "The following fields could not be mapped: "
                            + ", ".join(missing_fields)
                        )

                    # --------------------------------------
                    # STEP 4: POPULATE FORM
                    # --------------------------------------

                    with st.spinner(
                        "Populating the uploaded form..."
                    ):

                        output, output_type = populate_form(
                            file_bytes,
                            file_type,
                            mapping,
                            employee
                        )

                    if not output:
                        raise ValueError(
                            "Document generation returned empty output."
                        )

                    output_type = str(output_type).lower().lstrip(".")

                    if output_type not in ["docx", "pdf"]:
                        raise ValueError(
                            f"Unsupported generated file type: {output_type}"
                        )

                    # --------------------------------------
                    # STEP 5: GENERATION SUCCESS
                    # --------------------------------------

                    st.divider()

                    st.header("06  |  Generated Document")

                    st.success(
                        "Employee form generated successfully!"
                    )

                    result_col1, result_col2 = st.columns(2)

                    with result_col1:

                        with st.container(border=True):

                            st.caption("EMPLOYEE ID")

                            st.subheader(employee_id)

                    with result_col2:

                        with st.container(border=True):

                            st.caption("DOCUMENT STATUS")

                            st.subheader("Ready for download")

                    # --------------------------------------
                    # STEP 6: DOWNLOAD
                    # --------------------------------------

                    mime_type = (
                        "application/vnd.openxmlformats-officedocument."
                        "wordprocessingml.document"
                        if output_type == "docx"
                        else "application/pdf"
                    )

                    st.download_button(
                        label="⬇  Download Completed Form",
                        data=output,
                        file_name=(
                            f"{employee_id}_completed.{output_type}"
                        ),
                        mime=mime_type,
                        use_container_width=True
                    )

                except Exception as e:

                    st.error(
                        f"Form generation failed: {e}"
                    )

    except Exception as e:

        st.error(
            f"File processing failed: {e}"
        )


# ==========================================================
# 8. EMPTY STATE
# ==========================================================

else:

    st.divider()

    st.markdown("### Your document workspace is ready.")

    st.info(
        "Upload an Excel employee database and an existing "
        "form template to begin automating document generation."
    )

    info_col1, info_col2, info_col3 = st.columns(3)

    with info_col1:

        with st.container(border=True):

            st.markdown("### 📊")

            st.markdown("**Upload Data**")

            st.caption(
                "Provide employee information through Excel."
            )

    with info_col2:

        with st.container(border=True):

            st.markdown("### ✨")

            st.markdown("**Ask AI**")

            st.caption(
                "Identify the employee using a natural-language query."
            )

    with info_col3:

        with st.container(border=True):

            st.markdown("### 📄")

            st.markdown("**Generate Form**")

            st.caption(
                "Automatically populate and download the document."
            )


# ==========================================================
# 9. FOOTER
# ==========================================================

st.markdown(
    """
    <div class="footer">
        FormFlow AI | Intelligent Document Automation
          <br>
          Powered by AI Innovation Team
    </div>
    """,
    unsafe_allow_html=True
)
