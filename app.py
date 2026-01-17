import streamlit as st

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Food Recommendation System", page_icon="🍽️")

st.title("🍽️ What should we eat today?")
st.write("Enter what you have, and we’ll suggest what you can cook quickly!")

# ---------------- RECIPE DATABASE ----------------
recipes = [
    # ---------------- EASY ----------------
    {"name": "Egg Fried Rice", "ingredients": ["egg", "rice", "oil", "veggies"], "time": 20, "difficulty": "easy", "type": "non-veg"},
    {"name": "Veg Fried Rice", "ingredients": ["rice", "oil", "veggies"], "time": 20, "difficulty": "easy", "type": "veg"},
    {"name": "Aloo Jeera", "ingredients": ["potato", "cumin seeds", "oil"], "time": 20, "difficulty": "easy", "type": "veg"},
    {"name": "Scrambled Eggs", "ingredients": ["eggs", "butter", "salt", "pepper"], "time": 10, "difficulty": "easy", "type": "non-veg"},
    {"name": "Veg Grilled Sandwich", "ingredients": ["bread", "vegetables", "butter", "cheese"], "time": 15, "difficulty": "easy", "type": "veg"},

    # ---------------- MEDIUM ----------------
    {"name": "Paneer Bhurji", "ingredients": ["paneer", "onion", "tomato", "spices"], "time": 25, "difficulty": "medium", "type": "veg"},
    {"name": "Pasta", "ingredients": ["pasta", "oil", "sauce"], "time": 20, "difficulty": "medium", "type": "veg"},
    {"name": "Chicken Sandwich", "ingredients": ["bread", "chicken", "butter"], "time": 20, "difficulty": "medium", "type": "non-veg"},
    {"name": "Lemon Rice", "ingredients": ["rice", "lemon juice", "peanuts"], "time": 15, "difficulty": "medium", "type": "veg"},
    {"name": "Creamy Mushroom Toast", "ingredients": ["mushroom", "cream", "garlic", "bread"], "time": 20, "difficulty": "medium", "type": "veg"},
    {"name": "Pasta Salad", "ingredients": ["boiled pasta", "veggies", "olive oil", "herbs"], "time": 20, "difficulty": "medium", "type": "veg"},

    # ---------------- ELABORATE ----------------
    {"name": "Chicken Curry", "ingredients": ["chicken", "onion", "tomato", "spices"], "time": 40, "difficulty": "elaborate", "type": "non-veg"},
    {"name": "Rajma Masala", "ingredients": ["kidney beans", "onion", "tomato", "spices"], "time": 35, "difficulty": "elaborate", "type": "veg"},
    {"name": "Dal Tadka", "ingredients": ["toor dal", "garlic", "cumin", "ghee"], "time": 30, "difficulty": "elaborate", "type": "veg"}
]

# ---------------- USER INPUT ----------------
ingredients_input = st.text_input(
    "🥕 What ingredients do you have? (comma separated)",
    placeholder="egg, rice, oil"
)

time_available = st.slider(
    "⏱️ How much time do you have? (minutes)",
    5, 60, 20
)

food_type = st.selectbox(
    "🥗 What do you want?",
    ["veg", "non-veg"]
)

difficulty = st.selectbox(
    "🔥 How simple should the food be?",
    ["easy", "medium", "elaborate"]
)

# ---------------- AI LOGIC ----------------
def recommend_food(user_ingredients, time_available, food_type, difficulty):
    suggestions = []

    for recipe in recipes:
        if recipe["type"] != food_type:
            continue
        if recipe["difficulty"] != difficulty:
            continue
        if recipe["time"] > time_available:
            continue

        overlap = set(recipe["ingredients"]) & set(user_ingredients)
        score = len(overlap) / len(recipe["ingredients"])

        if score > 0:
            suggestions.append((recipe["name"], score, recipe["ingredients"], recipe["time"]))

    suggestions.sort(key=lambda x: x[1], reverse=True)
    return suggestions

# ---------------- BUTTON ----------------
if st.button("🍳 Recommend Food"):
    if not ingredients_input:
        st.warning("Please enter ingredients first.")
    else:
        user_ingredients = [i.strip().lower() for i in ingredients_input.split(",")]
        results = recommend_food(user_ingredients, time_available, food_type, difficulty)

        if results:
            st.success("Here’s what you can cook:")
            for r in results[:3]:
                st.write(f"✅ **{r[0]}**")
                st.write(f"Ingredients: {', '.join(r[2])}")
                st.write(f"⏱️ Time needed: {r[3]} minutes")
                st.write("---")
        else:
            st.error("No suitable dish found. Try changing inputs.")

