# Import required libraries
import random  # For picking random cards during quiz
from app import deck  # Import the shared global deck from app.py

# ============================================================================
# CLI FUNCTIONS - Command-line version of the flash card app
# ============================================================================

def add_card():
    """CLI function to add a card by asking user for input
    
    This is for the command-line version. The API version uses POST /add_card route.
    """
    front = input("Enter the front of the card:")  # Ask user for the question
    back = input("Enter the back of the card:")  # Ask user for the answer
    deck[front] = back  # Store the card in the shared global deck dictionary
    
def quiz():
    """CLI function to run a quiz loop asking user questions
    
    This is for the command-line version. The API version uses GET /quiz and POST /check_answer routes.
    """
    while True:  # Loop until user decides to quit
        front = random.choice(list(deck))  # Pick a random card question
        correct_answer = deck[front]  # Get the correct answer
        
        user_answer = input(f"What is {front}?")  # Ask the user to answer

        if user_answer != correct_answer:  # Check if answer is wrong
            print("Wrong.")  # Tell user they're wrong
            continue  # Continue to next question
        else:  # If answer is correct
            print("Correct!")  # Tell user they're correct
            continue  # Continue to next question

def main():
    """CLI main function to run the command-line version of the flash card app
    
    This is the original CLI version. Now the API in app.py is the primary interface.
    """
    print("Welcome to the Flash Card App!")  # Welcome message
    print("Before we quiz, you must create a card.")
    print("After creating a card, we can quiz.")
    print("Let's begin by creating a card.")
    
    user_input = None  # Initialize variable to track if user wants to add more cards
    
    # Keep asking user to add cards until they say "N"
    while user_input is None or user_input.upper() == "Y":
        add_card()  # Call CLI add_card function
        user_input = input("Are you ready to add another card? [Y/N]")  # Ask if they want to add more
    
    quiz()  # Start the CLI quiz loop
    
# Run the CLI version if this file is executed directly
if __name__ == "__main__":  # This runs if program.py is executed directly (not imported)
    main()  # Start the command-line interface
