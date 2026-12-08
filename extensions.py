from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect


# Datenbankverwaltung
db = SQLAlchemy()

# Datenbankmigration
migrate = Migrate()

# Benutzeranmeldung
login_manager = LoginManager()

# Schutz vor manipulierten Formularanfragen
csrf = CSRFProtect()