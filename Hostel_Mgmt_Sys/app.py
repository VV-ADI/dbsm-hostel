import sys
import os

# Make sure the app root is on the path
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask
from config import Config


def create_app():
    app = Flask(__name__)
    app.secret_key = Config.SECRET_KEY

    # Register blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.rooms import rooms_bp
    from routes.fees import fees_bp
    from routes.complaints import complaints_bp
    from routes.visitors import visitors_bp
    from routes.leaves import leaves_bp
    from routes.mess import mess_bp
    from routes.notices import notices_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(rooms_bp)
    app.register_blueprint(fees_bp)
    app.register_blueprint(complaints_bp)
    app.register_blueprint(visitors_bp)
    app.register_blueprint(leaves_bp)
    app.register_blueprint(mess_bp)
    app.register_blueprint(notices_bp)
    app.register_blueprint(admin_bp)

    return app


if __name__ == '__main__':
    if '--init-db' in sys.argv:
        print("Initializing database...")
        from models.db import init_database
        init_database()
        print("Done. Run 'python app.py' to start the server.")
        sys.exit(0)

    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
