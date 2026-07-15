from flask import Flask

from adapters.input.tarea_controller import tarea_bp

app = Flask(__name__)

app.register_blueprint(tarea_bp)

if __name__ == "__main__":
    app.run(debug=True)