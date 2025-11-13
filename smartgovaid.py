# SmartGovAid – Pure Python Rule-Based Scheme Recommender
# Author: Manya Gupta
# Features: Dictionary-driven rule engine, scheme descriptions, demo mode for preloaded test users

import sys

print("=== Welcome to SmartGovAid ===\n")

# Check if demo mode
demo_mode = False
if len(sys.argv) > 1 and sys.argv[1].lower() == "demo":
    demo_mode = True

# Store all schemes in a list of dictionaries
schemes = [
    {
        "name": "Senior Citizen Pension",
        "min_age": 60,
        "max_income": 500000,
        "description": "Provides ₹1000/month to citizens above 60 with income below 5L"
    },
    {
        "name": "Student Scholarship",
        "max_age": 25,
        "category": "student",
        "description": "Covers tuition fees for students under 25"
    },
    {
        "name": "Low-Income Assistance",
        "max_income": 100000,
        "description": "Financial support for citizens with very low income"
    },
    {
        "name": "SC/ST Grant",
        "category": ["sc", "st"],
        "description": "Special grants for SC/ST category citizens"
    },
    {
        "name": "OBC Subsidy",
        "category": "obc",
        "max_income": 300000,
        "description": "Subsidy for OBC category with income under 3L"
    },
    {
        "name": "Women Empowerment Scheme",
        "gender": "female",
        "max_income": 400000,
        "description": "Support for women with income under 4L"
    },
    {
        "name": "Farmer Support Scheme",
        "occupation": "farmer",
        "max_income": 600000,
        "description": "Aid for farmers with income under 6L"
    },
    {
        "name": "Unemployment Aid",
        "income_zero": True,
        "description": "Financial help for unemployed individuals"
    },
    {
        "name": "Disability Allowance",
        "disability": True,
        "description": "Allowance for persons with disabilities"
    }
]

# Preloaded demo users
demo_users = [
    {"age": 65, "income": 50000, "category": "sc", "gender": "female", "occupation": "farmer", "disability": True},
    {"age": 22, "income": 80000, "category": "student", "gender": "male", "occupation": "", "disability": False},
    {"age": 40, "income": 0, "category": "general", "gender": "male", "occupation": "", "disability": False},
    {"age": 30, "income": 250000, "category": "obc", "gender": "male", "occupation": "", "disability": False},
    {"age": 28, "income": 350000, "category": "general", "gender": "female", "occupation": "", "disability": False},
    {"age": 55, "income": 90000, "category": "st", "gender": "male", "occupation": "farmer", "disability": False},
    {"age": 70, "income": 450000, "category": "general", "gender": "male", "occupation": "", "disability": False},
    {"age": 35, "income": 550000, "category": "general", "gender": "male", "occupation": "farmer", "disability": False}
]

# Function to check eligibility
def check_eligibility(user):
    age = user["age"]
    income = user["income"]
    category = user["category"]
    gender = user["gender"]
    occupation = user["occupation"]
    disability = user["disability"]

    eligible_schemes = []

    for scheme in schemes:
        is_eligible = True

        # Age conditions
        if "min_age" in scheme and age < scheme["min_age"]:
            is_eligible = False
        if "max_age" in scheme and age > scheme["max_age"]:
            is_eligible = False

        # Income conditions
        if "max_income" in scheme and income > scheme["max_income"]:
            is_eligible = False
        if "income_zero" in scheme and income != 0:
            is_eligible = False

        # Category condition
        if "category" in scheme:
            if isinstance(scheme["category"], list):
                if category not in scheme["category"]:
                    is_eligible = False
            else:
                if category != scheme["category"]:
                    is_eligible = False

        # Gender condition
        if "gender" in scheme and gender != scheme["gender"]:
            is_eligible = False

        # Occupation condition
        if "occupation" in scheme and occupation != scheme["occupation"]:
            is_eligible = False

        # Disability condition
        if "disability" in scheme and disability != scheme["disability"]:
            is_eligible = False

        # If eligible, add to list
        if is_eligible:
            eligible_schemes.append(f"{scheme['name']}: {scheme['description']}")

    return eligible_schemes

# Main execution
if demo_mode:
    print("=== Demo Mode: Preloaded Test Users ===\n")
    for i, user in enumerate(demo_users, 1):
        print(f"User {i}: {user}")
        result = check_eligibility(user)
        if result:
            for s in result:
                print("-", s)
        else:
            print("- No schemes available for given details")
        print("\n" + "-"*50 + "\n")
else:
    # Collect user inputs
    age = int(input("Enter your age: "))
    income = int(input("Enter your annual income: "))
    category = input("Enter your category (Student/General/SC/ST/OBC): ").strip().lower()
    gender = input("Enter your gender (Male/Female): ").strip().lower()
    occupation = input("Enter your occupation: ").strip().lower()
    disability_input = input("Do you have a disability? (Yes/No): ").strip().lower()
    disability = True if disability_input == "yes" else False

    user = {
        "age": age, "income": income, "category": category,
        "gender": gender, "occupation": occupation, "disability": disability
    }

    result = check_eligibility(user)
    print("\nBased on your details, you are eligible for:\n")
    if result:
        for s in result:
            print("-", s)
    else:
        print("- No schemes available for given details")
