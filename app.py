import os
from urllib.parse import quote_plus

from flask import Flask, render_template
from dotenv import load_dotenv

from models import db
from controllers.main_controller import main_controller
from controllers.db_controller import db_bp
from controllers.auth_controller import auth_bp
from controllers.dashboard_controller import dashboard_bp
from controllers.hr_controller import hr_bp
from controllers.applicant_controller import applicant_bp


load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

app = Flask(__name__, template_folder="templates", static_folder="static")
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

mysql_user = os.getenv("MYSQL_USER", "root")
mysql_password = os.getenv("MYSQL_PASSWORD", "")
mysql_host = os.getenv("MYSQL_HOST", "localhost")
mysql_port = os.getenv("MYSQL_PORT", "3306")
mysql_db = os.getenv("MYSQL_DB") or os.getenv("MYSQL_DATABASE", "internship_db")

encoded_user = quote_plus(mysql_user)
encoded_password = quote_plus(mysql_password)
app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"mysql+pymysql://{encoded_user}:{encoded_password}"
    f"@{mysql_host}:{mysql_port}/{mysql_db}"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

app.register_blueprint(main_controller)
app.register_blueprint(db_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(hr_bp)
app.register_blueprint(applicant_bp)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)