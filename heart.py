import streamlit as st

st.set_page_config(
    page_title="Heart Disease Dataset",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Dataset Viewer")

st.write("Heart Disease Dataset with sorting and pagination")

delimiter = st.selectbox(
    "Select delimiter",
    [",", ";", "|", "\t"],
    index=0,
    format_func=lambda x:
        "Comma (,)" if x == ","
        else "Semicolon (;)" if x == ";"
        else "Pipe (|)" if x == "|"
        else "Tab (\\t)"
)

with open("heart.csv", "r", encoding="utf-8-sig") as file:
    lines = file.read().splitlines()

data = []

for line in lines:
    row = line.split(delimiter)
    data.append(row)

if len(data) == 0:
    st.error("Dataset is empty.")
    st.stop()

columns = data[0]

rows = data[1:]

records = []

for row in rows:

    if len(row) != len(columns):
        continue

    record = {}

    for i in range(len(columns)):
        record[columns[i].strip()] = row[i].strip()

    records.append(record)

st.subheader("📊 Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Rows", len(records))

with col2:
    st.metric("Total Columns", len(columns))

st.write("Columns:")

st.write(columns)

st.subheader("🔃 Sorting")

col1, col2 = st.columns(2)

with col1:
    sort_column = st.selectbox(
        "Select column",
        columns
    )

with col2:
    sort_order = st.selectbox(
        "Sort order",
        ["Ascending", "Descending"]
    )

def convert_value(value):
    try:
        return float(value)
    except ValueError:
        return value.lower()

records.sort(
    key=lambda x: convert_value(x[sort_column]),
    reverse=(sort_order == "Descending")
)

st.subheader("📄 Pagination")

rows_per_page = st.selectbox(
    "Rows per page",
    [5, 10, 20, 50],
    index=0
)

total_rows = len(records)

total_pages = (
    total_rows + rows_per_page - 1
) // rows_per_page

if "page" not in st.session_state:
    st.session_state.page = 1

if st.session_state.page > total_pages:
    st.session_state.page = total_pages

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    if st.button("⬅ Previous"):
        if st.session_state.page > 1:
            st.session_state.page -= 1

with col2:
    st.markdown(
        f"<h3 style='text-align:center;'>"
        f"Page {st.session_state.page} of {total_pages}"
        f"</h3>",
        unsafe_allow_html=True
    )

with col3:
    if st.button("Next ➡"):
        if st.session_state.page < total_pages:
            st.session_state.page += 1

page = st.session_state.page

start = (page - 1) * rows_per_page

end = start + rows_per_page

page_data = records[start:end]

st.subheader("❤️ Heart Disease Dataset")

st.write(
    f"Showing rows {start + 1} to "
    f"{min(end, total_rows)} of {total_rows}"
)

st.dataframe(
    page_data,
    use_container_width=True,
    height=500
)