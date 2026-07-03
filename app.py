import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import date

# CSV file
FILE = "expenses.csv"

# Create CSV if it doesn't exist
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])
    df.to_csv(FILE, index=False)

# Title
st.title("💰 AI Expense Tracking Agent")
st.write("Track your expenses and receive smart budget suggestions.")

# Monthly Budget
budget = st.number_input(
    "Enter Monthly Budget (₹)",
    min_value=1000,
    value=20000
)

st.header("Add Expense")

expense_date = st.date_input("Date", date.today())

category = st.selectbox(
    "Category",
    [
        "Food",
        "Transport",
        "Shopping",
        "Bills",
        "Entertainment",
        "Healthcare",
        "Education",
        "Other"
    ]
)

amount = st.number_input(
    "Amount (₹)",
    min_value=1,
    value=100
)

description = st.text_input("Description")

# Save Expense
if st.button("Save Expense"):

    new_expense = pd.DataFrame({
        "Date": [expense_date],
        "Category": [category],
        "Amount": [amount],
        "Description": [description]
    })

    df = pd.read_csv(FILE)

    df = pd.concat([df, new_expense], ignore_index=True)

    df.to_csv(FILE, index=False)

    st.success("Expense Saved Successfully!")

# Read Data
df = pd.read_csv(FILE)

st.header("Expense History")
st.dataframe(df)

if len(df) > 0:

    total = df["Amount"].sum()

    remaining = budget - total

    st.header("Expense Summary")

    st.write("### Total Expense")
    st.write(f"₹ {total}")

    st.write("### Remaining Budget")
    st.write(f"₹ {remaining}")

    # Category Wise Summary
    category_total = df.groupby("Category")["Amount"].sum()

    st.header("Category-wise Spending")
    st.dataframe(category_total)

    # Highest Spending Category
    highest = category_total.idxmax()

    st.success(f"Highest Spending Category: {highest}")

    # Expense Chart
    st.header("Expense Chart")

    fig, ax = plt.subplots()

    category_total.plot(kind="bar", ax=ax)

    ax.set_xlabel("Category")
    ax.set_ylabel("Amount")

    st.pyplot(fig)

    # AI Analysis
    st.header("🤖 AI Agent Analysis")

    if total > budget:

        st.error("⚠ Budget Exceeded!")

    elif total > budget * 0.8:

        st.warning("⚠ You have used more than 80% of your monthly budget.")

    else:

        st.success("✅ Your spending is under control.")

    # Smart Suggestions
    food = df[df["Category"] == "Food"]["Amount"].sum()

    shopping = df[df["Category"] == "Shopping"]["Amount"].sum()

    entertainment = df[df["Category"] == "Entertainment"]["Amount"].sum()

    education = df[df["Category"] == "Education"]["Amount"].sum()

    st.header("💡 AI Suggestions")

    if food > 5000:
        st.info("Reduce restaurant spending and cook at home more often.")

    if shopping > 3000:
        st.info("Avoid unnecessary shopping this month.")

    if entertainment > 2000:
        st.info("Reduce entertainment expenses to increase savings.")

    if education > 5000:
        st.info("Education expenses are high. Plan future payments carefully.")

    if remaining > 0:
        st.success(f"You can still save ₹{remaining} this month.")

    else:
        st.error("You have no remaining budget.")