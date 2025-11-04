from core.user_manager import update_user_goal
from utils.validators import input_decimal

def set_savings_goal(user):
    goal = input_decimal("Enter your savings goal: ")
    update_user_goal(user, goal, "goal")
    print("Savings goal updated.")

def set_monthly_budget(user):
    budget = input_decimal("Enter your monthly budget: ")
    update_user_goal(user, budget, "budget")
    print("Monthly budget updated.")
