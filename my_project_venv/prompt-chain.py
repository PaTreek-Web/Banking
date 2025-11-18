# prompt-chain.py
# Bank Customer Support Prompt Chain - Final Submission Version
# Meets ALL requirements: run_prompt_chain(), returns list of 5 stages

import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key safely from .env file (NEVER hardcode your key!)
load_dotenv()

# Create client using environment variable
client = OpenAI(api_key=os.getenv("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"))

# Optional: Safety check
if not client.api_key:
    raise ValueError("OPENAI_API_KEY not found! Create a .env file with your key.")


def run_prompt_chain(query: str):
    """
    REQUIRED FUNCTION NAME: run_prompt_chain()
    Input: customer query (string)
    Output: list of exactly 5 strings (one per stage)
    """
    outputs = []

    # STAGE 1: Interpret intent
    prompt1 = f"""You are a bank customer support AI.
Customer query: "{query}"
Interpret the customer's intent in 1-2 clear sentences."""
    
    resp1 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": prompt1}],
        temperature=0.3
    )
    intent = resp1.choices[0].message.content.strip()
    outputs.append(intent)

    # STAGE 2: Map to possible categories
    prompt2 = f"""Customer query: "{query}"
Interpreted intent: "{intent}"

From this list only:
Account Opening, Billing Issue, Account Access, Transaction Inquiry,
Card Services, Account Statement, Loan Inquiry, General Information

Suggest 2-3 possible categories and briefly explain why each might apply."""
    
    resp2 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": prompt2}]
    )
    possible_categories = resp2.choices[0].message.content.strip()
    outputs.append(possible_categories)

    # STAGE 3: Choose the single best category
    prompt3 = f"""Based on:
Query: "{query}"
Intent: "{intent}"
Possible categories: "{possible_categories}"

Select ONLY the single best category from the list.
Then explain your choice in one sentence."""
    
    resp3 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": prompt3}]
    )
    chosen_output = resp3.choices[0].message.content.strip()
    # Extract just the category name for next steps
    chosen_category = chosen_output.split("\n")[0].strip()
    outputs.append(chosen_output)

    # STAGE 4: Extract details needed
    prompt4 = f"""Category: "{chosen_category}"
Original query: "{query}"

List:
- Details already provided by customer
- Up to 3 additional details still needed
If nothing more needed → say "No additional details required" """
    
    resp4 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": prompt4}]
    )
    details = resp4.choices[0].message.content.strip()
    outputs.append(details)

    # STAGE 5: Generate final friendly response
    prompt5 = f"""You are a polite Nigerian bank customer support agent.
Category: "{chosen_category}"
Customer query: "{query}"
Details: "{details}"

Write a short, friendly reply (under 100 words).
Acknowledge the issue, ask for missing info if any, and end with:
'How else may I assist you today?'"""
    
    resp5 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": prompt5}],
        temperature=0.7
    )
    final_response = resp5.choices[0].message.content.strip()
    outputs.append(final_response)

    return outputs  # ← Exactly 5 items as required


# Test when running the file directly
if __name__ == "__main__":
    print("BANK CUSTOMER SUPPORT AI - Type your complaint below\n" + "="*60)
    
    # This line asks the customer to type
    customer_query = input("Your message: ").strip()
    
    if not customer_query:
        customer_query = "My card no dey work since morning"  # default if empty
    
    print("\nProcessing your request...\n")
    
    result = run_prompt_chain(customer_query)
    
    for i, output in enumerate(result, 1):
        print(f"STAGE {i}:\n{output}\n{'-'*60}")
    
    print("DONE! Thank you for banking with us.")