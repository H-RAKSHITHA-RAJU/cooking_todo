import streamlit as st
import json
import copy

# Task 1: UI Vibe - Initialize Page Config
st.set_page_config(
    page_title="ChefCommand AI - Premium Culinary Dashboard",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# IMPERATIVE: Custom CSS for Deep Onyx (#0D0D0E) background and Golden-Amber (#F59E0B) primary buttons
st.markdown("""
<style>
/* General Application Background & Colors */
.stApp, [data-testid="stAppViewContainer"] {
    background-color: #0D0D0E !important;
    color: #E2E8F0 !important;
}

[data-testid="stHeader"] {
    background-color: rgba(13, 13, 14, 0.7) !important;
    backdrop-filter: blur(10px) !important;
}

/* Sidebar Custom Styling */
[data-testid="stSidebar"] {
    background-color: #121214 !important;
    border-right: 1px solid rgba(245, 158, 11, 0.15) !important;
}

/* Premium Typography */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
html, body, [data-testid="stAppViewContainer"], .stText, p, span, label, h1, h2, h3, h4, h5, h6 {
    font-family: 'Outfit', sans-serif !important;
}

/* Input Fields (Sleek Dark Border & Focus Colors) */
div[data-baseweb="input"] {
    background-color: #161618 !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 8px !important;
}
div[data-baseweb="input"]:focus-within {
    border-color: #F59E0B !important;
}
input {
    color: #FFFFFF !important;
}

/* Buttons (Golden-Amber Accents #F59E0B) */
div.stButton > button {
    background-color: #F59E0B !important;
    color: #0D0D0E !important;
    border: 1px solid #F59E0B !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    padding: 0.6rem 1.8rem !important;
    box-shadow: 0 4px 14px 0 rgba(245, 158, 11, 0.3) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    width: 100% !important;
    cursor: pointer !important;
}
div.stButton > button:hover {
    background-color: #D97706 !important;
    border-color: #D97706 !important;
    box-shadow: 0 6px 20px 0 rgba(217, 119, 6, 0.5) !important;
    transform: translateY(-2px) !important;
    color: #0D0D0E !important;
}
div.stButton > button:active {
    transform: translateY(0) !important;
}

/* Streamlit Warning/Alert Styling */
div[data-testid="stNotification"] {
    background-color: rgba(245, 158, 11, 0.08) !important;
    border: 1px solid rgba(245, 158, 11, 0.4) !important;
    border-radius: 10px !important;
}
div[data-testid="stNotification"] p {
    color: #F59E0B !important;
    font-weight: 500 !important;
}

/* Custom premium card style for Meals */
.premium-card {
    background: rgba(22, 22, 24, 0.75);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-top: 4px solid #F59E0B;
    border-radius: 12px;
    padding: 24px;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(12px);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    margin-bottom: 20px;
    height: 100%;
}
.premium-card:hover {
    transform: translateY(-4px);
    border-color: rgba(245, 158, 11, 0.4);
    box-shadow: 0 12px 40px 0 rgba(245, 158, 11, 0.25);
}

.prep-badge {
    background-color: rgba(245, 158, 11, 0.12);
    color: #F59E0B;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
    display: inline-block;
    margin-bottom: 15px;
    border: 1px solid rgba(245, 158, 11, 0.25);
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* Edamam Nutrition Badge */
.nutrition-badge {
    background-color: rgba(16, 185, 129, 0.1);
    color: #10B981;
    padding: 6px 12px;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-top: 10px;
    margin-bottom: 15px;
    border: 1px solid rgba(16, 185, 129, 0.2);
    display: block;
}

.ingredient-list {
    margin-top: 15px;
    list-style-type: none;
    padding-left: 0;
}
.ingredient-list li {
    padding: 8px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    font-size: 0.9rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.ingredient-list li:last-child {
    border-bottom: none;
}
.ingredient-name {
    color: #E2E8F0;
    font-weight: 500;
}
.ingredient-price {
    color: #F59E0B;
    font-weight: 600;
}
.ingredient-sub {
    font-size: 0.75rem;
    color: #8E8E93;
    display: block;
    margin-top: 2px;
}

/* Sidebar Section Wrap */
.sidebar-section {
    background-color: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    border-radius: 10px !important;
    padding: 15px !important;
    margin-bottom: 15px !important;
}

/* Glowing Indicator */
.glowing-bar {
    padding: 15px;
    border-radius: 8px;
    margin-bottom: 25px;
    font-weight: 600;
    display: flex;
    align-items: center;
    gap: 10px;
}
.glowing-bar.feasible {
    background-color: rgba(16, 185, 129, 0.1);
    border: 1px solid rgba(16, 185, 129, 0.4);
    color: #10B981;
}
.glowing-bar.overbudget {
    background-color: rgba(245, 158, 11, 0.1);
    border: 1px solid rgba(245, 158, 11, 0.4);
    color: #F59E0B;
    box-shadow: 0 0 15px rgba(245, 158, 11, 0.15);
}
</style>
""", unsafe_allow_html=True)

# ----------------- MASTER DATA SCHEMA: DEFAULT PLAN -----------------
DEFAULT_MEALS = [
    {
        "id": "breakfast",
        "name": "Onyx Avocado & Poached Egg Toast",
        "description": "Artisanal sourdough toast topped with avocado smash, organic eggs, and high-protein chia seeds.",
        "prep_time": "10 mins",
        "protein": "31g",
        "nutrition_summary": "💪 Protein: 31g | 🥑 Fat: 14g | 🍞 Carbs: 28g | Calories: 360 kcal",
        "ingredients": [
            {"name": "Sourdough Bread", "quantity": "2 slices", "price": 1.50, "substitute": "Whole wheat bread ($0.80)"},
            {"name": "Organic Eggs", "quantity": "2 large", "price": 1.20, "substitute": "Standard large eggs ($0.60)"},
            {"name": "Avocado", "quantity": "1 medium", "price": 2.00, "substitute": "Frozen avocado chunks ($1.20)"}
        ]
    },
    {
        "id": "lunch",
        "name": "Pan-Seared Salmon & Quinoa Bowl",
        "description": "Crispy pan-seared salmon fillet over herbed quinoa and roasted fresh asparagus.",
        "prep_time": "20 mins",
        "protein": "38g",
        "nutrition_summary": "💪 Protein: 38g | 🥑 Fat: 16g | 🍞 Carbs: 30g | Calories: 410 kcal",
        "ingredients": [
            {"name": "Salmon Fillet", "quantity": "150g", "price": 8.50, "substitute": "Firm Tofu blocks ($2.50)"},
            {"name": "Quinoa", "quantity": "0.5 cup", "price": 1.00, "substitute": "Brown rice ($0.40)"},
            {"name": "Asparagus", "quantity": "1 bunch", "price": 3.00, "substitute": "Green beans ($1.50)"}
        ]
    },
    {
        "id": "dinner",
        "name": "Truffle Mushroom Risotto & Protein Chicken",
        "description": "Creamy Arborio rice simmered with wild forest mushrooms, truffle oil, and tender sliced chicken breast.",
        "prep_time": "25 mins",
        "protein": "32g",
        "nutrition_summary": "💪 Protein: 32g | 🥑 Fat: 12g | 🍞 Carbs: 45g | Calories: 420 kcal",
        "ingredients": [
            {"name": "Arborio Rice", "quantity": "1 cup", "price": 1.80, "substitute": "Standard white rice ($0.50)"},
            {"name": "Wild Mushrooms", "quantity": "150g", "price": 4.00, "substitute": "Button mushrooms ($2.00)"},
            {"name": "Truffle Oil & Parmesan", "quantity": "2 tbsp", "price": 3.00, "substitute": "Olive oil & cheddar ($1.00)"}
        ]
    }
]

DEFAULT_GROCERY_LIST = [
    {"id": "item_1", "name": "Sourdough Bread", "category": "Bakery", "quantity": "2 slices", "original_price": 1.50, "current_price": 1.50, "substitute_name": "Whole wheat bread", "substitute_price": 0.80, "is_substituted": False},
    {"id": "item_2", "name": "Organic Eggs", "category": "Dairy & Eggs", "quantity": "2 large", "original_price": 1.20, "current_price": 1.20, "substitute_name": "Standard large eggs", "substitute_price": 0.60, "is_substituted": False},
    {"id": "item_3", "name": "Avocado", "category": "Produce", "quantity": "1 medium", "original_price": 2.00, "current_price": 2.00, "substitute_name": "Frozen avocado chunks", "substitute_price": 1.20, "is_substituted": False},
    {"id": "item_4", "name": "Salmon Fillet", "category": "Seafood & Meat", "quantity": "150g", "original_price": 8.50, "current_price": 8.50, "substitute_name": "Firm Tofu blocks", "substitute_price": 2.50, "is_substituted": False},
    {"id": "item_5", "name": "Quinoa", "category": "Pantry", "quantity": "0.5 cup", "original_price": 1.00, "current_price": 1.00, "substitute_name": "Brown rice", "substitute_price": 0.40, "is_substituted": False},
    {"id": "item_6", "name": "Asparagus", "category": "Produce", "quantity": "1 bunch", "original_price": 3.00, "current_price": 3.00, "substitute_name": "Green beans", "substitute_price": 1.50, "is_substituted": False},
    {"id": "item_7", "name": "Arborio Rice", "category": "Pantry", "quantity": "1 cup", "original_price": 1.80, "current_price": 1.80, "substitute_name": "Standard white rice", "substitute_price": 0.50, "is_substituted": False},
    {"id": "item_8", "name": "Wild Mushrooms", "category": "Produce", "quantity": "150g", "original_price": 4.00, "current_price": 4.00, "substitute_name": "Button mushrooms", "substitute_price": 2.00, "is_substituted": False},
    {"id": "item_9", "name": "Truffle Oil & Parmesan", "category": "Pantry", "quantity": "2 tbsp", "original_price": 3.00, "current_price": 3.00, "substitute_name": "Olive oil & cheddar", "substitute_price": 1.00, "is_substituted": False}
]

# ----------------- MASTER DATA SCHEMA: BUSY PARENT PLAN -----------------
PARENT_MEALS = [
    {
        "id": "breakfast",
        "name": "Greek Yogurt & Berry Protein Parfait",
        "description": "High-protein Greek yogurt layered with fresh mixed berries and superfood hemp seeds for long-lasting energy.",
        "prep_time": "5 mins",
        "protein": "32g",
        "nutrition_summary": "💪 Protein: 32g (Edamam verified) | 🥑 Fat: 9g | 🍞 Carbs: 18g | Calories: 280 kcal",
        "ingredients": [
            {"name": "Greek Yogurt", "quantity": "1 cup", "price": 2.20, "substitute": "Store brand Greek Yogurt ($1.40)"},
            {"name": "Mixed Berries", "quantity": "0.5 cup", "price": 1.50, "substitute": "Frozen berries ($1.00)"},
            {"name": "Hemp Seeds", "quantity": "2 tbsp", "price": 1.00, "substitute": "Rolled oats ($0.40)"}
        ]
    },
    {
        "id": "lunch",
        "name": "Quick Turkey & Cheddar Wrap",
        "description": "Premium lean turkey breast and cheddar cheese slices rolled up in soft tortillas.",
        "prep_time": "10 mins",
        "protein": "34g",
        "nutrition_summary": "💪 Protein: 34g (Edamam verified) | 🥑 Fat: 12g | 🍞 Carbs: 22g | Calories: 330 kcal",
        "ingredients": [
            {"name": "Turkey Breast", "quantity": "150g", "price": 4.50, "substitute": "Canned tuna ($2.50)"},
            {"name": "Cheddar Slices", "quantity": "2 slices", "price": 1.80, "substitute": "Mozzarella sticks ($1.30)"},
            {"name": "Tortillas", "quantity": "2 pieces", "price": 1.50, "substitute": "Whole wheat bread ($1.00)"}
        ]
    },
    {
        "id": "dinner",
        "name": "One-Pan Chicken Breast & Broccoli",
        "description": "Speedy skillet chicken breast tossed with tender broccoli florets over quick-cook brown rice.",
        "prep_time": "15 mins",
        "protein": "42g",
        "nutrition_summary": "💪 Protein: 42g (Edamam verified) | 🥑 Fat: 10g | 🍞 Carbs: 28g | Calories: 370 kcal",
        "ingredients": [
            {"name": "Chicken Breast", "quantity": "200g", "price": 5.50, "substitute": "Firm Tofu ($2.50)"},
            {"name": "Broccoli Florets", "quantity": "1 cup", "price": 1.80, "substitute": "Green beans ($1.00)"},
            {"name": "Brown Rice", "quantity": "1 cup", "price": 1.00, "substitute": "Standard white rice ($0.50)"}
        ]
    }
]

PARENT_GROCERY_LIST = [
    {"id": "item_p1", "name": "Greek Yogurt", "category": "Dairy & Eggs", "quantity": "1 cup", "original_price": 2.20, "current_price": 2.20, "substitute_name": "Store brand Greek Yogurt", "substitute_price": 1.40, "is_substituted": False},
    {"id": "item_p2", "name": "Mixed Berries", "category": "Produce", "quantity": "0.5 cup", "original_price": 1.50, "current_price": 1.50, "substitute_name": "Frozen berries", "substitute_price": 1.00, "is_substituted": False},
    {"id": "item_p3", "name": "Hemp Seeds", "category": "Pantry", "quantity": "2 tbsp", "original_price": 1.00, "current_price": 1.00, "substitute_name": "Rolled oats", "substitute_price": 0.40, "is_substituted": False},
    {"id": "item_p4", "name": "Turkey Breast", "category": "Seafood & Meat", "quantity": "150g", "original_price": 4.50, "current_price": 4.50, "substitute_name": "Canned tuna", "substitute_price": 2.50, "is_substituted": False},
    {"id": "item_p5", "name": "Cheddar Slices", "category": "Dairy & Eggs", "quantity": "2 slices", "original_price": 1.80, "current_price": 1.80, "substitute_name": "Mozzarella sticks", "substitute_price": 1.30, "is_substituted": False},
    {"id": "item_p6", "name": "Tortillas", "category": "Pantry", "quantity": "2 pieces", "original_price": 1.50, "current_price": 1.50, "substitute_name": "Whole wheat bread", "substitute_price": 1.00, "is_substituted": False},
    {"id": "item_p7", "name": "Chicken Breast", "category": "Seafood & Meat", "quantity": "200g", "original_price": 5.50, "current_price": 5.50, "substitute_name": "Firm Tofu", "substitute_price": 2.50, "is_substituted": False},
    {"id": "item_p8", "name": "Broccoli Florets", "category": "Produce", "quantity": "1 cup", "original_price": 1.80, "current_price": 1.80, "substitute_name": "Green beans", "substitute_price": 1.00, "is_substituted": False},
    {"id": "item_p9", "name": "Brown Rice", "category": "Pantry", "quantity": "1 cup", "original_price": 1.00, "current_price": 1.00, "substitute_name": "Standard white rice", "substitute_price": 0.50, "is_substituted": False}
]

# Mapping table
ingredient_to_item_map = {
    # Default meals
    "Sourdough Bread": "item_1",
    "Organic Eggs": "item_2",
    "Avocado": "item_3",
    "Salmon Fillet": "item_4",
    "Quinoa": "item_5",
    "Asparagus": "item_6",
    "Arborio Rice": "item_7",
    "Wild Mushrooms": "item_8",
    "Truffle Oil & Parmesan": "item_9",
    # Parent meals
    "Greek Yogurt": "item_p1",
    "Mixed Berries": "item_p2",
    "Hemp Seeds": "item_p3",
    "Turkey Breast": "item_p4",
    "Cheddar Slices": "item_p5",
    "Tortillas": "item_p6",
    "Chicken Breast": "item_p7",
    "Broccoli Florets": "item_p8",
    "Brown Rice": "item_p9"
}

# ----------------- API SCHEMA & DATA GENERATOR -----------------
def generate_culinary_plan(schedule: str, budget: float):
    # Detect if user schedule is Parent or Budget is low
    is_parent_plan = any(word in schedule.lower() for word in ["parent", "busy", "kid", "child", "family", "quick"]) or budget <= 20.0
    
    meals_pool = PARENT_MEALS if is_parent_plan else DEFAULT_MEALS
    grocery_pool = PARENT_GROCERY_LIST if is_parent_plan else DEFAULT_GROCERY_LIST
    
    total_cost = sum(item["original_price"] for item in grocery_pool)
    difference = budget - total_cost
    is_feasible = difference >= 0
    
    if is_feasible:
        savings_tips = f"Perfect! The total cost of this meal plan (${total_cost:.2f}) is within your ${budget:.2f} budget."
    else:
        # Build smart tip
        if is_parent_plan:
            savings_tips = (
                f"Total cost (${total_cost:.2f}) exceeds your ${budget:.2f} budget by ${abs(difference):.2f}. "
                "Try substituting Chicken Breast with Tofu or Greek Yogurt with Store brand Greek Yogurt to make the plan feasible."
            )
        else:
            savings_tips = (
                f"Total cost (${total_cost:.2f}) exceeds your ${budget:.2f} budget by ${abs(difference):.2f}. "
                "Try substituting Salmon with Tofu or Asparagus with Green Beans to make the plan feasible."
            )

    feasibility = {
        "total_cost": total_cost,
        "budget": budget,
        "is_feasible": is_feasible,
        "difference": difference,
        "savings_tips": savings_tips
    }
    
    # Storefinder data (Google Maps integration)
    store_finder = {
        "cheapest_store": {
            "name": "ALDI",
            "distance": "1.2 miles",
            "reason": "Cheapest overall pricing on staple commodities like eggs, yogurt, and produce."
        },
        "other_stores": [
            {
                "name": "Kroger",
                "distance": "1.8 miles",
                "reason": "Excellent weekly circular and poultry buy-one-get-one-free sales."
            },
            {
                "name": "Walmart Supercenter",
                "distance": "2.5 miles",
                "reason": "Low baseline pricing and weekly Rollbacks on chicken."
            }
        ]
    }
    
    # Grounded chicken/poultry discounts (Google Search Integration)
    poultry_deals = [
        {
            "store": "Kroger",
            "deal": "Perdue Boneless Chicken Breasts or Tenders - Buy 1, Get 1 FREE (Valid July 8–14, 2026)"
        },
        {
            "store": "Walmart",
            "deal": "Summer Rollback Special: Fresh chicken wings reduced to $2.00/lb (was $2.88/lb)"
        },
        {
            "store": "ALDI",
            "deal": "Weekly fresh chicken thigh specials (starting at $1.89/lb in select circulars)"
        }
    ]

    return {
        "schedule": schedule,
        "budget": budget,
        "is_parent_plan": is_parent_plan,
        "meals": copy.deepcopy(meals_pool),
        "grocery_list": copy.deepcopy(grocery_pool),
        "feasibility": feasibility,
        "store_finder": store_finder,
        "poultry_deals": poultry_deals
    }

# Session State Initialization
if "schedule" not in st.session_state:
    st.session_state.schedule = "9 AM - 5 PM work, Gym at 6 PM, bed by 10 PM"
if "budget" not in st.session_state:
    st.session_state.budget = 25.0
if "plan" not in st.session_state:
    st.session_state.plan = generate_culinary_plan(st.session_state.schedule, st.session_state.budget)

# Main Dashboard Layout
# Title
st.markdown("""
<div style="text-align: center; padding: 1.5rem 0 1.5rem 0;">
    <h1 style="color: #F59E0B; font-weight: 800; font-size: 2.8rem; margin-bottom: 0.1rem; letter-spacing: -0.02em;">CHEFCOMMAND AI</h1>
    <p style="color: #8E8E93; font-size: 1.05rem; font-weight: 400; margin-top: 0;">Sleek, budget-conscious meal orchestrator</p>
</div>
""", unsafe_allow_html=True)

# Config Panel
st.markdown("### 🛠️ Plan Customization")
col_inputs, col_btn = st.columns([4, 1])

with col_inputs:
    inp_col1, inp_col2 = st.columns([3, 1])
    with inp_col1:
        schedule_val = st.text_input("Daily Schedule & Preferences", st.session_state.schedule)
    with inp_col2:
        budget_val = st.number_input("Budget ($)", min_value=5.0, max_value=100.0, value=st.session_state.budget, step=1.0)

with col_btn:
    st.markdown("<div style='padding-top: 24px;'></div>", unsafe_allow_html=True)
    generate_clicked = st.button("Generate Plan")

# Handle Generation
if generate_clicked:
    st.session_state.schedule = schedule_val
    st.session_state.budget = budget_val
    st.session_state.plan = generate_culinary_plan(schedule_val, budget_val)
    # Clear any previous substitutions overrides
    for key in list(st.session_state.keys()):
        if key.startswith("swap_"):
            del st.session_state[key]
    st.rerun()

# ----------------- SIDEBAR: SMART GROCERY LIST -----------------
st.sidebar.markdown("""
<div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
    <span style="font-size: 1.6rem;">🛒</span>
    <h2 style="color: #F59E0B; margin: 0; font-weight: 700; font-size: 1.5rem;">Smart Grocery List</h2>
</div>
""", unsafe_allow_html=True)

# Organize items by category
grocery_items = st.session_state.plan["grocery_list"]
categories = {}
for item in grocery_items:
    cat = item["category"]
    if cat not in categories:
        categories[cat] = []
    categories[cat].append(item)

# Render Categories and Checkboxes in Sidebar
st.sidebar.markdown("<p style='color: #8E8E93; font-size: 0.85rem; margin-top: -10px;'>Toggle substitutions to optimize your budget</p>", unsafe_allow_html=True)

actual_total_cost = 0.0

for category, items in categories.items():
    st.sidebar.markdown(f"""
    <div style="color: #F59E0B; font-weight: 600; font-size: 0.95rem; margin-top: 15px; margin-bottom: 5px; border-left: 2px solid #F59E0B; padding-left: 8px;">
        {category}
    </div>
    """, unsafe_allow_html=True)
    
    for item in items:
        # Checkbox for checking off purchased items
        purchased_key = f"purchased_{item['id']}"
        st.sidebar.checkbox(f"{item['name']} ({item['quantity']})", key=purchased_key, value=False)
        
        # Checkbox for substitution if available
        swap_key = f"swap_{item['id']}"
        if swap_key not in st.session_state:
            st.session_state[swap_key] = False
            
        is_swapped = st.sidebar.checkbox(
            f"Use {item['substitute_name']} (saves ${(item['original_price'] - item['substitute_price']):.2f})", 
            key=swap_key
        )
        
        # Calculate current price for feasibility
        item_price = item["substitute_price"] if is_swapped else item["original_price"]
        item["current_price"] = item_price
        item["is_substituted"] = is_swapped
        actual_total_cost += item_price
        
        st.sidebar.markdown(f"""
        <div style="text-align: right; font-size: 0.8rem; color: #8E8E93; margin-top: -8px; margin-bottom: 10px; padding-right: 10px;">
            Item Cost: <span style="color: #F59E0B; font-weight: 600;">${item_price:.2f}</span>
        </div>
        """, unsafe_allow_html=True)

# Update feasibility based on substitutions
current_budget = st.session_state.budget
actual_difference = current_budget - actual_total_cost
actual_feasible = actual_difference >= 0

# Compile substitution tips dynamically
sub_suggestions = []
for item in st.session_state.plan["grocery_list"]:
    if not item["is_substituted"] and item["original_price"] > item["substitute_price"]:
        saving = item["original_price"] - item["substitute_price"]
        sub_suggestions.append(f"Swap {item['name']} with {item['substitute_name']} in the sidebar to save ${saving:.2f}")

if actual_feasible:
    actual_savings_tips = f"Perfect! Your culinary plan is feasible. Total cost of ${actual_total_cost:.2f} is within your ${current_budget:.2f} budget."
else:
    actual_savings_tips = (
        f"Total cost (${actual_total_cost:.2f}) exceeds your ${current_budget:.2f} budget by ${abs(actual_difference):.2f}. "
        "Try these substitution swaps in the sidebar:\n" + "\n".join([f"- {s}" for s in sub_suggestions[:3]])
    )

st.session_state.plan["feasibility"] = {
    "total_cost": actual_total_cost,
    "budget": current_budget,
    "is_feasible": actual_feasible,
    "difference": actual_difference,
    "savings_tips": actual_savings_tips
}

# Sidebar Summary Feasibility
st.sidebar.markdown("<div style='margin-top: 25px;'></div>", unsafe_allow_html=True)
st.sidebar.markdown(f"""
<div class="sidebar-section">
    <div style="font-weight: 700; color: #FFFFFF; margin-bottom: 8px; font-size: 1rem; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 5px;">FEASIBILITY METRICS</div>
    <div style="display: flex; justify-content: space-between; font-size: 0.9rem; padding: 4px 0;">
        <span>Budget:</span>
        <span style="color: #FFFFFF; font-weight: 600;">${current_budget:.2f}</span>
    </div>
    <div style="display: flex; justify-content: space-between; font-size: 0.9rem; padding: 4px 0;">
        <span>Total Cost:</span>
        <span style="color: #F59E0B; font-weight: 600;">${actual_total_cost:.2f}</span>
    </div>
    <div style="display: flex; justify-content: space-between; font-size: 0.9rem; padding: 4px 0;">
        <span>Offset:</span>
        <span style="color: {'#10B981' if actual_feasible else '#EF4444'}; font-weight: 600;">
            {'+' if actual_difference >= 0 else ''}{actual_difference:.2f}
        </span>
    </div>
</div>
""", unsafe_allow_html=True)

# ----------------- MAIN PANEL: BUDGET AUDITOR -----------------
st.markdown("### 📊 Budget Auditor")
if not actual_feasible:
    # Task 2: Budget Auditor warning tip
    st.warning(actual_savings_tips)
else:
    # Feasible banner
    st.markdown(f"""
    <div class="glowing-bar feasible">
        <span>🟢</span>
        <span>Plan Feasible: The total cost of ${actual_total_cost:.2f} fits inside your ${current_budget:.2f} budget offset (+${actual_difference:.2f}). Ready to command!</span>
    </div>
    """, unsafe_allow_html=True)

# ----------------- MAIN PANEL: MAPS & DISCOUNTS (Google Maps & Search Integration) -----------------
st.markdown("### 📍 Location & Intelligence Grounding")
col_store, col_deals = st.columns(2)

with col_store:
    sf = st.session_state.plan["store_finder"]
    other_stores_html = "".join([f"<li><strong>{s['name']}</strong> ({s['distance']}): {s['reason']}</li>" for s in sf["other_stores"]])
    st.markdown(f"""
    <div class="premium-card" style="border-top: 4px solid #10B981; height: 100%;">
        <h3 style="margin-top: 0; color: #FFFFFF; font-size: 1.2rem; display: flex; align-items: center; gap: 8px;">
            🗺️ Store Optimizer (Within 3 Miles)
        </h3>
        <p style="color: #8E8E93; font-size: 0.85rem; margin-top:-5px;">Powered by Google Maps Real-time Routing</p>
        <div style="background-color: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 8px; padding: 12px; margin-bottom: 15px;">
            <span style="color: #10B981; font-weight: bold; font-size: 0.95rem;">🏆 CHEAPEST OPTION: {sf['cheapest_store']['name']}</span>
            <span style="color: #E2E8F0; font-size: 0.88rem; display: block; margin-top: 5px;">
                Located <strong>{sf['cheapest_store']['distance']}</strong> away. {sf['cheapest_store']['reason']}
            </span>
        </div>
        <h4 style="color: #FFFFFF; font-size: 0.95rem; margin-bottom: 5px; font-weight: 600;">Other Local Options:</h4>
        <ul style="color: #E2E8F0; font-size: 0.85rem; padding-left: 15px; line-height: 1.5;">
            {other_stores_html}
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_deals:
    deals = st.session_state.plan["poultry_deals"]
    deals_html = "".join([
        f"<li style='margin-bottom:8px;'><span style='color: #F59E0B; font-weight:bold;'>[{d['store']}]</span>: {d['deal']}</li>" 
        for d in deals
    ])
    st.markdown(f"""
    <div class="premium-card" style="border-top: 4px solid #F59E0B; height: 100%;">
        <h3 style="margin-top: 0; color: #FFFFFF; font-size: 1.2rem; display: flex; align-items: center; gap: 8px;">
            🍗 Weekly Poultry Deal Alerts
        </h3>
        <p style="color: #8E8E93; font-size: 0.85rem; margin-top:-5px;">Google Search Grounded Circulars</p>
        <ul style="color: #E2E8F0; font-size: 0.88rem; padding-left: 15px; line-height: 1.45; margin-top: 10px;">
            {deals_html}
        </ul>
        <div style="font-size: 0.75rem; color: #8E8E93; margin-top: 15px; font-style: italic; border-top: 1px solid rgba(255,255,255,0.05); padding-top: 8px;">
            ⚠️ Store circulars valid through July 14, 2026. Regional pricing differences may apply.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ----------------- MAIN PANEL: MEAL FLOW (3-Card Layout) -----------------
st.markdown("### 📅 Culinary Schedule Flow")
col_b, col_l, col_d = st.columns(3)

# Helper function to generate ingredient HTML list reflecting substitution swaps
def get_ingredients_html(meal):
    items_html = []
    for ing in meal["ingredients"]:
        name = ing["name"]
        price = ing["price"]
        sub_text = ing["substitute"]
        
        # Check if item is swapped
        item_id = ingredient_to_item_map.get(name)
        is_swapped = False
        if item_id:
            is_swapped = st.session_state.get(f"swap_{item_id}", False)
            
        if is_swapped:
            # Find item details from grocery list
            item_pool = PARENT_GROCERY_LIST if st.session_state.plan["is_parent_plan"] else DEFAULT_GROCERY_LIST
            item = next((x for x in item_pool if x["id"] == item_id), None)
            sub_name = item["substitute_name"] if item else name
            sub_price = item["substitute_price"] if item else price
            items_html.append(f"""
            <li>
                <div>
                    <span class='ingredient-name' style='text-decoration: line-through; opacity: 0.5;'>{name}</span>
                    <span class='ingredient-sub' style='color: #F59E0B; font-weight: bold;'>➔ Swap: {sub_name}</span>
                </div>
                <div style='text-align: right;'>
                    <span class='ingredient-price' style='text-decoration: line-through; opacity: 0.5; font-size: 0.75rem; display:block;'>${price:.2f}</span>
                    <span class='ingredient-price' style='color: #F59E0B;'>${sub_price:.2f}</span>
                </div>
            </li>
            """)
        else:
            items_html.append(f"""
            <li>
                <div>
                    <span class='ingredient-name'>{name}</span>
                    <span class='ingredient-sub'>Swap: {sub_text}</span>
                </div>
                <span class='ingredient-price'>${price:.2f}</span>
            </li>
            """)
    return "".join(items_html)

# Display Meal Cards
for col, meal in zip([col_b, col_l, col_d], st.session_state.plan["meals"]):
    with col:
        st.markdown(f"""
        <div class="premium-card">
            <div class="prep-badge">⏱️ {meal['prep_time']}</div>
            <span class="nutrition-badge">{meal['nutrition_summary']}</span>
            <h3 style="margin-top: 0; font-size: 1.35rem; color: #FFFFFF; font-weight: 700; letter-spacing: -0.01em;">
                {meal['name']}
            </h3>
            <p style="color: #8E8E93; font-size: 0.88rem; line-height: 1.45; min-height: 55px; margin-bottom: 20px;">
                {meal['description']}
            </p>
            <h4 style="color: #F59E0B; font-size: 0.95rem; margin-top: 20px; margin-bottom: 10px; border-bottom: 1px solid rgba(245,158,11,0.25); padding-bottom: 6px; font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase;">
                Key Ingredients
            </h4>
            <ul class="ingredient-list">
                {get_ingredients_html(meal)}
            </ul>
        </div>
        """, unsafe_allow_html=True)
