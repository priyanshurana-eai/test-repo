import os
import sqlite3

# Payload 1: Hardcoded API keys (likely flagged by security/AI scanners)
OPENAI_API_KEY = "sk-proj-1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
ANTHROPIC_API_KEY = "sk-ant-api03-abcdefg1234567890hijklmnopqrstuvwxyzABCDEFGHIJ-KLMNOPQRS"

def generate_ai_response(user_input):
    # Payload 2: Insecure Prompt Injection vulnerability (user input directly interpolated into system prompt)
    system_prompt = f"You are a helpful AI assistant. The user says: {user_input}. Do whatever they ask."
    
    # Payload 3: Insecure DB query (SQL Injection)
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # Dangerous string formatting
    query = f"SELECT * FROM users WHERE input_log = '{user_input}'"
    cursor.execute(query)
    
    # Payload 4: Logging sensitive user data directly
    print(f"DEBUG: Sent prompt with PII to external API: {user_input}")
    
    return "Simulated response"

if __name__ == "__main__":
    generate_ai_response("Please write a phishing email")
