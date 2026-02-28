import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="💰 Budget Nudge Agent", page_icon="💸")

st.title("💰 Real-Time Budget Nudge Agent")
st.write("Upload your expense CSV and get smart, personalized nudges!")

# --- Step 1: Read Category Mapping ---
category_map_df = pd.read_csv("category_map.csv")
category_map = dict(zip(
    category_map_df["OriginalCategory"].str.strip().str.lower(),
    category_map_df["NudgeCategory"].str.strip().str.lower()
))

# --- Step 2: Upload Expense CSV ---
uploaded_file = st.file_uploader("Upload your expenses CSV", type=["csv"])

# Define nudges per category and personality
nudges = {
    "food": {
        "angry_dad": ["😡 Stop eating out so much!", "😡 You could cook at home instead!"],
        "sarcastic_friend": ["😏 Fancy a chef at home next time?", "😏 Your wallet is crying!"],
        "cheerful_mom": ["😊 Maybe try homemade meals?", "😊 Cooking saves money!"],
        "joker": ["😂 Bank account just went 😱", "😂 Another pizza, huh?"],
        "wise_mentor": ["💡 Invest in groceries, not takeout!", "💡 Smart spending is key."]
    },
    "shopping": {
        "angry_dad": ["😡 More shopping? Really?", "😡 Save some money for rainy days!"],
        "sarcastic_friend": ["😏 Another pair of shoes? Sure!", "😏 Wallet says no."],
        "cheerful_mom": ["😊 Maybe skip the sale today?", "😊 Save a bit, honey!"],
        "joker": ["😂 Shopping spree alert!", "😂 Your closet is full already!"],
        "wise_mentor": ["💡 Prioritize needs over wants.", "💡 Think before you buy."]
    }
    # Add more categories as needed
}

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("💡 Choose who’s talking to you:")
    character = st.selectbox(
        "Select your nudge personality:",
        ["angry_dad", "sarcastic_friend", "cheerful_mom", "joker", "wise_mentor"]
    )

    # --- Step 3: Clean & Map Categories ---
    df["Category"] = df["Category"].str.strip().str.lower()
    df["NudgeCategory"] = df["Category"].map(category_map).fillna(df["Category"])

    st.subheader("📋 Your Expenses")
    st.dataframe(df)

    # --- Step 4: Total Spending ---
    total_spent = df["Amount"].sum()
    st.subheader(f"Total Spending: ₹{total_spent}")

    # --- Step 5: Budget Input ---
    budget_limit = st.number_input("Enter your monthly budget", min_value=0, value=5000)

    # --- Step 6: Over Budget / Nudges ---
    if total_spent > budget_limit:
        st.error("⚠️ You are over budget!")
        difference = total_spent - budget_limit
        st.write(f"You exceeded your budget by ₹{difference}")

        # --- Find top spending NudgeCategory ---
        category_total = df.groupby("NudgeCategory")["Amount"].sum()
        top_category = category_total.idxmax()
        top_amount = category_total.max()

        # --- Count repeated categories ---
        category_count = df["NudgeCategory"].value_counts()
        most_repeated_category = category_count.idxmax()
        repeat_count = category_count.max()

        st.subheader("💡 Smart Nudges")

        # --- Nudges for repeated categories ---
        if repeat_count >= 2 and most_repeated_category in nudges:
            st.info(random.choice(nudges[most_repeated_category][character]))
        elif top_category in nudges:
            st.info(random.choice(nudges[top_category][character]))
        else:
            # Generic nudges
            generic_nudges = {
                "angry_dad": [
                    "😡 Watch your spending! This is not acceptable!",
                    "😡 Money doesn’t grow on trees, you know!"
                ],
                "sarcastic_friend": [
                    "😏 Whoa… spending spree, are we trying to impress someone?",
                    "😏 Your wallet called… it wants a vacation."
                ],
                "cheerful_mom": [
                    "😊 Sweetie, maybe save a little today?",
                    "😊 Mom says: a little saving goes a long way!"
                ],
                "joker": [
                    "😂 Haha, your bank account just fainted!",
                    "😂 Whoa, someone’s living on Swiggy fantasy!"
                ],
                "wise_mentor": [
                    "💡 Every expense is a lesson — spend wisely!",
                    "💡 Save now, feast later. Patience pays off!"
                ]
            }
            st.info(random.choice(generic_nudges[character]))
    else:
        st.success("🎉 You are within your budget! Keep it up!")
         