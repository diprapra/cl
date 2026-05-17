# ---------------- Intelligent Calculator Website ---------------- #
# Hostable on Render + GitHub

from flask import Flask, render_template_string, request
import math

app = Flask(__name__)

# ---------------- HTML ---------------- #

HTML = """

<!DOCTYPE html>
<html>
<head>

    <title>Intelligent Calculator</title>

    <style>

        body{
            font-family: Arial;
            background: linear-gradient(to right,#00c6ff,#0072ff);
            margin:0;
            padding:0;
        }

        .title{
            text-align:center;
            color:white;
            padding:20px;
            font-size:35px;
            font-weight:bold;
        }

        .container{
            width:50%;
            margin:auto;
            background:white;
            padding:30px;
            border-radius:15px;
            margin-top:30px;
            box-shadow:0px 0px 10px gray;
        }

        input{
            width:100%;
            padding:15px;
            font-size:18px;
            margin-bottom:20px;
            border-radius:5px;
            border:1px solid gray;
        }

        button{
            width:100%;
            padding:15px;
            background:#0072ff;
            color:white;
            border:none;
            font-size:18px;
            border-radius:5px;
            cursor:pointer;
        }

        button:hover{
            background:#0056cc;
        }

        .result{
            margin-top:20px;
            padding:15px;
            background:#f2f2f2;
            border-radius:5px;
            font-size:20px;
        }

        .info{
            margin-top:20px;
            background:#eef7ff;
            padding:15px;
            border-radius:5px;
        }

    </style>

</head>

<body>

<div class="title">
    Intelligent Calculator
</div>

<div class="container">

<form method="POST">

    <input type="text"
           name="expression"
           placeholder="Example: 25 + 5 * 2 or sqrt(81)"
           required>

    <button type="submit">
        Calculate
    </button>

</form>

{% if result %}

<div class="result">

    <b>Result:</b> {{result}}

</div>

{% endif %}

<div class="info">

<h3>Supported Operations:</h3>

<ul>
    <li>Addition → +</li>
    <li>Subtraction → -</li>
    <li>Multiplication → *</li>
    <li>Division → /</li>
    <li>Power → **</li>
    <li>Square Root → sqrt(81)</li>
    <li>Sin → sin(90)</li>
    <li>Cos → cos(0)</li>
    <li>Tan → tan(45)</li>
    <li>Log → log(10)</li>
</ul>

</div>

</div>

</body>
</html>

"""

# ---------------- Calculator Logic ---------------- #

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        expression = request.form["expression"]

        try:

            allowed_names = {
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log10,
                "pi": math.pi,
                "e": math.e
            }

            result = eval(expression, {"__builtins__": None}, allowed_names)

        except Exception as e:
            result = "Invalid Expression"

    return render_template_string(HTML, result=result)

# ---------------- Run Website ---------------- #

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)