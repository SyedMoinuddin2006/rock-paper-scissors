from flask import Flask, render_template, request, jsonify
import random

# Update the folder paths and create the Flask app
app = Flask(__name__, template_folder='views', static_folder='public')

@app.route('/')
def index():
    """Render the main game page."""
    # Update the HTML filename to render
    return render_template('game_page.html')

@app.route('/play', methods=['POST'])
def play():
    """Handle the game logic."""
    user_choice = request.json.get('choice')
    options = ['rock', 'paper', 'scissors']
    computer_choice = random.choice(options)
    
    # Game logic remains the same
    result = ''
    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'scissors' and computer_choice == 'paper') or \
         (user_choice == 'paper' and computer_choice == 'rock'):
        result = "You win!"
    else:
        result = "You lose!"

    return jsonify({
        'user_choice': user_choice,
        'computer_choice': computer_choice,
        'result': result
    })

if __name__ == '__main__':
    app.run(debug=True)