import json
import requests
import os

# --- Global Variables ---
# This list will store all our expense records during a single session.
expenses = []

# The new Chat Completions API is a centralized endpoint.
API_URL = "https://router.huggingface.co/v1/chat/completions"

# --- Securely Load API Token ---
# Load the Hugging Face token from environment variables for better security.
try:
    HF_TOKEN = os.environ['HF_TOKEN']
except KeyError:
    print("HF_TOKEN environment variable not set.")
    print("Please set your Hugging Face token before running.")
    exit()

# Set up the authorization headers for all API requests.
headers = {"Authorization": f"Bearer {HF_TOKEN}"}


def add_expense_with_ai():
    """
    Handles the core AI interaction: takes user input, sends it to the HF API,
    and processes the structured JSON list that is returned.
    """
    print("\nTell me about your expense(s)...")
    user_input = input("> ")

    # The system prompt acts as the AI's core instruction set.
    system_prompt = "You are an expert expense tracker. Analyze the user input and extract all expenses. The category for each expense must be one of these: Food, Travel, Rent, Utilities, Entertainment, or Other. Return ONLY a single JSON list of objects, where each object has 'category' and 'amount' keys. If there is only one expense, still return it inside a list. If there are no expenses, return an empty list []."
    
    try:
        print("Sending request to AI... (this may take a moment)")
        
        response = requests.post(API_URL, headers=headers, json={
            "model": "mistralai/Mistral-7B-Instruct-v0.2:featherless-ai", # Specify the model to be used by the router.
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            "temperature": 0.1, # Lower temperature for more predictable, less creative output.
            "max_tokens": 150
        })

        response_json = response.json()

        # Gracefully handle any errors returned by the API.
        if 'error' in response_json:
            print(f"API Error: {response_json['error']}")
            return

        # Navigate the nested response to get the AI's actual text output.
        message_content = response_json["choices"][0]["message"]["content"]
        
        # Isolate the JSON list from the potentially messy raw string output.
        list_start_index = message_content.find('[')
        list_end_index = message_content.rfind(']') + 1
        
        if list_start_index != -1 and list_end_index != -1:
            json_str = message_content[list_start_index:list_end_index]
            expense_list = json.loads(json_str)
            
            if not expense_list:
                print("AI did not find any expenses.")
                return

            # Process each extracted expense and add it to our main list.
            for expense_data in expense_list:
                expense_data['amount'] = float(expense_data['amount'])
                expenses.append(expense_data)
                print(f"AI successfully added: {expense_data['category']} - ${expense_data['amount']:.2f}")
        else:
            print("Sorry, the AI returned an invalid format.")
            print(f"Raw AI output: {message_content}")

    except Exception as e:
        print(f"An unexpected error occurred. Error: {e}")


def show_summary():
    """Calculates and displays a summary of all expenses, grouped by category."""
    if not expenses:
        # Handle the edge case where no expenses have been added yet.
        print("\nNo expenses recorded yet.")
        return

    print("\n--- Expense Summary ---")
    
    total_expenses = sum(expense["amount"] for expense in expenses)
    print(f"Total Expenses: ${total_expenses:.2f}")

    # Group expenses by category and sum their amounts.
    expenses_by_category = {}
    for expense in expenses:
        category = expense["category"]
        if category in expenses_by_category:
            expenses_by_category[category] += expense["amount"]
        else:
            expenses_by_category[category] = expense["amount"]
    
    print("\nExpenses by Category:")
    for category, total in expenses_by_category.items():
        print(f"- {category}: ${total:.2f}")
    
    print("-----------------------")


def main():
    """The main application loop that presents the user with choices."""
    while True:
        print("\nWhat would you like to do?")
        print("1. Add expense with AI")
        print("2. Show expense summary")
        print("3. Exit")
        
        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            add_expense_with_ai()
        elif choice == '2':
            show_summary()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# This standard Python construct ensures that main() is called only when the script is executed directly.
if __name__ == "__main__":
    main()