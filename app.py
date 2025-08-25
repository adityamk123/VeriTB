from flask import Flask, render_template, request, send_file
from generator import generate_testbench
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        module_name = request.form["module_name"]
        inputs = request.form["inputs"]
        outputs = request.form["outputs"]

        # Generate testbench
        filename = generate_testbench(module_name, inputs, outputs)
        return send_file(filename, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
