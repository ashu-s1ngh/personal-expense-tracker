# 🤖 AI-Powered Expense Tracker

A command-line expense tracker that uses a Hugging Face AI model to understand and parse expenses from natural language. This project was built as part of an intern assignment to demonstrate resourcefulness, problem-solving, and the ability to work with modern AI APIs.

---

### ✨ Features

* **Natural Language Processing:** Add single or multiple expenses in one sentence (e.g., "spent 150 on groceries and 200 for the metro ticket").
* **Smart Categorization:** The AI automatically assigns each expense to a relevant category (e.g., Food, Travel, Utilities).
* **Expense Summary:** View a clean summary of total expenses and a breakdown of spending by category.
* **Robust Error Handling:** The application gracefully handles API errors and unexpected user input.

---

### 🚀 Setup and Installation

To run this project locally, follow these steps:

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/ashu-s1ngh/personal-expense-tracker.git](https://github.com/ashu-s1ngh/personal-expense-tracker.git)
    cd ai-expense-tracker
    ```

2.  **Install Dependencies**
    This project uses the `requests` library.
    ```bash
    pip install requests
    ```

3.  **Set Up Environment Variable**
    This project requires a Hugging Face API token.
    * Create a **`write`** access token on [HuggingFace.co](https://huggingface.co).
    * Set it as an environment variable in your terminal. This command is session-specific.

    **On macOS or Linux (including Git Bash on Windows):**
    ```bash
    export HF_TOKEN=hf_YourTokenHere
    ```
    **On Windows (Command Prompt):**
    ```bash
    set HF_TOKEN=hf_YourTokenHere
    ```

4.  **Run the Application**
    Once the environment variable is set, run the script from the same terminal session.
    ```bash
    python tracker.py
    ```

---

### 💻 Development Journey & Problem-Solving

This section documents the key challenges encountered during development and the solutions implemented.

#### 1. Initial API Choice and Quota Issues
* **Problem:** The initial version of the app was built using the OpenAI API. It worked well but quickly hit the free tier's usage limit, resulting in `429 - insufficient_quota` errors. This made the app unusable without a paid plan.
* **Solution:** I demonstrated resourcefulness by switching to a free, powerful alternative suggested in the assignment prompt: the **Hugging Face Inference API**. This required refactoring the code to handle a different API structure, authentication method, and response format.

#### 2. Handling API Model Unavailability (404 Errors)
* **Problem:** While using the Hugging Face API, the script began failing with `404 Not Found` errors. This indicated that the specific AI model endpoints (`mistralai/Mistral-7B-Instruct-v0.2` and later `v0.1`) were either temporarily or permanently unavailable.
* **Solution:** I improved the error handling in the API request function to provide clearer error messages. The issue was resolved by pivoting to the more modern and stable **Chat Completions API** (`/v1/chat/completions`), a centralized router endpoint. This required a significant code refactor to match the new API's structured `messages` payload, which ultimately made the application more robust.

#### 3. Environment Variable Setup for Beginners
* **Problem:** When moving the API token from a `config.py` file to an environment variable for better security, I encountered issues where the token was "not set."
* **Solution:** Through debugging, I identified the root cause: a mismatch between the commands used (`set` vs. `export`) and the terminal environment (Command Prompt vs. Git Bash). I learned the correct syntax for my specific terminal (`export` for Git Bash) and the critical rule that environment variables are session-specific. This led to a reliable setup process.

#### 4. Parsing Multiple Expenses
* **Problem:** The initial AI prompt was designed to extract only one expense at a time. Entering a sentence with multiple expenses (e.g., "bought snacks for 20 and a ticket for 500") would confuse the AI and cause a parsing error.
* **Solution:** I engineered a more advanced prompt, instructing the AI to return a **JSON list of objects** instead of a single object. I then upgraded the Python code's parsing logic to find and process this list, allowing the app to handle multiple expenses in a single, user-friendly input.