from flask import Flask, render_template, request, redirect

app = Flask(__name__)

journal = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        day = request.form.get("day")
        task = request.form.get("task")

        if day and task:
            journal.append({"day": day, "task": task})

        return redirect("/")
    
    return render_template("index.html", journal=journal)

if __name__ == "__main__":
    app.run(debug=True)