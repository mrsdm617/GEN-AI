import random
from flask import Flask, render_template, request, Response
app=Flask(__name__)
last_data = []
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    records = int(request.form["records"])
    names = ["Arun", "Priya", "Kumar", "Divya", "Ravi", "Anitha"]
    cities = ["Chennai", "Madurai", "Coimbatore", "Trichy", "Salem"]
    data = []
    for i in range(1, records + 1):
        data.append({"id": i,
                  "name": random.choice(names),
                    "age": random.randint(18,60),
                      "city": random.choice(cities)})
    global last_data
    last_data = data
    return render_template("index.html", data=data, records=records)
@app.route("/download")
def download():
    output = "id,name,age,city\n"
    for row in last_data:
        output += f"{row['id']},{row['name']},{row['age']},{row['city']}\n"
    return Response(output, mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=synthetic_customers.csv"})    
if __name__ == "__main__":
    app.run(debug=True)