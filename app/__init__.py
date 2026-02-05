from flask import Flask
from flask_cors import CORS
from app.extension import db
from flask_migrate import Migrate
from config.database import DBConfig
from routes.route import api

app = Flask(__name__)
CORS(app)

# Database config
app.config.from_object(DBConfig)

db.init_app(app)

# Initialize database migration
Migrate(app, db)

# models intialize
from app.models import *

# Register blueprints
app.register_blueprint(api)

if __name__ == '__main__':
    app.run(debug=True)
