# Web interface for the RebTech calculator
# Serves the calculator functions via a Flask route

from flask import Flask, render_template, request
from calculator import add, subtract, multiply, divide, power, square_root, percentage

app = Flask(__name__)

OPERATIONS = {
    "add": (add, 2),
    "subtract": (subtract, 2),
    "multiply": (multiply, 2),
    "divide": (divide, 2),
    "power": (power, 2),
    "square_root": (square_root, 1),
    "percentage": (percentage, 2),
}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        operation = request.form.get("operation")
        try:
            a = float(request.form.get("a", 0))
            b = float(request.form.get("b", 0))

            func, arg_count = OPERATIONS[operation]
            result = func(a) if arg_count == 1 else func(a, b)
            result = round(result, 6)
        except ValueError as e:
            error = str(e)
        except Exception as e:
            error = f"Unexpected error: {e}"

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)