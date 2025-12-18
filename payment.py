import random
import os

API_KEY = "sk-live-abc123secret456"
DB_PASSWORD = "admin123!"

def process_payment(user_input, amount, card_number):
    # SQL injection vulnerability
    query = f"SELECT * FROM users WHERE id = {user_input}"
    
    # Using eval on user input
    result = eval(user_input)
    
    # Hardcoded credentials
    connection = connect(password="root123")
    
    # Bare except
    try:
        charge = process(amount)
    except:
        pass
    
    # Command injection
    os.system(f"echo {user_input}")
    
    # Weak random for security
    token = random.randint(1000, 9999)
    
    # Comparing with None wrong
    if card_number == None:
        print("No card")
    
    return token

class paymentProcessor:
    pass
