# Import required libraries
import random  # For picking random cards during quiz
import flask  # Flask web framework for building the API
from flask import request, render_template  # To handle incoming HTTP requests and render templates

# Global dictionary to store flash cards
# Key = front of card (question), Value = back of card (answer)
deck = {}

# Create Flask app instance
app = flask.Flask(__name__)  # __name__ tells Flask where to find resources

# HOME ROUTE - Simple welcome page
@app.route("/")  # Responds to GET requests to http://localhost:5000/
def home():
    """Display a simple welcome message"""
    # Serve the single-page frontend from templates/index.html
    return render_template("index.html")

# ADD CARD ROUTE - This is the API endpoint to add a new flash card
@app.route("/add_card", methods=["POST"])  # Only accepts POST requests
def add_card_api():
    """Add a new flash card to the deck via API
    
    Expected JSON input: {"front": "question", "back": "answer"}
    Returns: {"message": "Card added!"}
    """
    data = request.get_json()  # Get JSON data from the request body
    print("Received data:", data)  # Debug print to see what was received
    front = data.get("front")  # Extract the question
    back = data.get("back")  # Extract the answer
    deck[front] = back  # Store the card in the global deck dictionary
    return {"message": "Card added!"}  # Return success response

# QUIZ ROUTE - Get a random card for the user to answer
@app.route("/quiz", methods=["GET"])  # Only accepts GET requests
def get_quiz():
    """Get a random flash card question for the user to answer
    
    Returns: {"front": "random question"}
    Error: {"error": "No cards available"} if deck is empty
    """
    if not deck:  # Check if there are no cards
        return {"error": "No cards available"}, 400  # Return error with HTTP 400 status
    front = random.choice(list(deck))  # Pick a random question from the deck
    return {"front": front}  # Return the question to the frontend

# CHECK ANSWER ROUTE - Validate if user's answer is correct
@app.route("/check_answer", methods=["POST"])  # Only accepts POST requests
def check_answer():
    """Check if the user's answer to a flash card is correct
    
    Expected JSON input: {"front": "question", "answer": "user answer"}
    Returns: {"result": "Correct!"} or {"result": "Wrong.", "correct_answer": "actual answer"}
    """
    data = request.get_json()  # Get JSON data from the request
    front = data.get("front")  # Get the question from the request
    user_answer = data.get("answer")  # Get the user's answer from the request
    correct_answer = deck.get(front)  # Look up the correct answer from the deck
    
    if user_answer == correct_answer:  # Check if user's answer is correct
        return {"result": "Correct!"}  # Return success
    else:  # If answer is wrong
        return {"result": "Wrong.", "correct_answer": correct_answer}  # Return failure with hint

# Start the Flask web server
if __name__ == "__main__":  # This runs if the script is executed directly (not imported)
    app.run(debug=True)  # Start Flask server on http://127.0.0.1:5000 with debug mode ON
