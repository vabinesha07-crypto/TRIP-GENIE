
from flask import Flask
from config import Config
from database.db import init_db


def create_app():
    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(Config)

    # Register blueprints here if your project has them
    # Example:
    # from routes.main_routes import main
    # app.register_blueprint(main)

    return app


# Create Flask application
app = create_app()


if __name__ == "__main__":

    # Activate Flask application context
    with app.app_context():
        init_db()

    # Start Flask server
    app.run(debug=True)
