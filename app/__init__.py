from flask import Flask, render_template
from config import Config
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    @app.route("/")
    def home(): 
        a=6
        b=7
        message=(f"mr gallaher thinks the meaning of life is {str(a*b)}")      
        return render_template("index.html", message=message)
        
    return app
