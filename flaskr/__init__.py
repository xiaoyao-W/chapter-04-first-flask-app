# Import your dependencies
from flask import Flask, jsonify

# Define the create_app function
def create_app(test_config=None):
    # Create and configure the app
    app = Flask(__name__)

    # Define a route for the root URL ('/')
    # When a client sends a request to this path, the function below is executed
    @app.route('/')
    def hello_world():
        # Return a simple text response to the client
        return 'Hello, World!'
    
    @app.route('/smiley')
    def smiley():
        return ':)'
   

    # Return the Flask application instance
    return app