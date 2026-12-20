"""Smart Medical Insurance Prediction — Flask web app."""
import os

from flask import Flask

from insurance_app.storage import database_path
from insurance_app.users import init_users


def create_app(test_config=None):
    """Application factory: build and configure the Flask app."""
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get('SECRET_KEY', 'dev-only-change-me'),
        DATABASE=str(database_path()),
    )
    if test_config:
        app.config.update(test_config)
    init_users(app.config['DATABASE'])

    from routes import about, account, auth, compare, dashboard, history, predict
    app.register_blueprint(auth.bp)
    app.register_blueprint(predict.bp)
    app.register_blueprint(history.bp)
    app.register_blueprint(compare.bp)
    app.register_blueprint(dashboard.bp)
    app.register_blueprint(account.bp)
    app.register_blueprint(about.bp)
    return app


if __name__ == '__main__':
    create_app().run(
        host=os.getenv('HOST', '127.0.0.1'),
        port=int(os.getenv('PORT', '5000')),
        debug=os.getenv('FLASK_DEBUG') == '1'
    )