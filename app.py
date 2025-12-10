import json
import os
from flask import Flask, render_template, request

app = Flask(__name__)

DATA_FILE = os.path.join("data", "recipes.json")

# Ensure data directory and file exist
os.makedirs("data", exist_ok=True)
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

def load_recipes():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_recipes(recipes):
    with open(DATA_FILE, "w") as f:
        json.dump(recipes, f, indent=4)

@app.route("/")
def index():
    recipes = load_recipes()
    return render_template("index.html", recipes=recipes)

@app.route("/recipes")
def recipes():
    recipes = load_recipes()
    return render_template("page1.html", recipes=recipes)

@app.route("/add", methods=["GET", "POST"])
def add_recipe():
    recipes = load_recipes()
    message = None

    if request.method == "POST":
        name = request.form.get("name")
        ingredients = request.form.get("ingredients")
        instructions = request.form.get("instructions")

        new_recipe = {
            "name": name,
            "ingredients": ingredients,
            "instructions": instructions
        }

        recipes.append(new_recipe)
        save_recipes(recipes)
        message = f"Recipe '{name}' added successfully!"

    return render_template("page2.html", message=message, recipes=recipes)

if __name__ == "__main__":
    app.run(debug=True)