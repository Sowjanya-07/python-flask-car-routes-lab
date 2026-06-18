from flask import Flask

app = Flask(__name__)

# Existing models array
existing_models = ['Beedle', 'Crossroads', 'M2', 'Panique']

# Default route
@app.route('/')
def index():
    return "Welcome to Flatiron Cars"

# Route for model
@app.route('/<model>')
def model_route(model):
    if model in existing_models:
        return f"Flatiron {model} is in our fleet!"
    else:
        return f"No models called {model} exists in our catalog"
