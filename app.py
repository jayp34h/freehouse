from flask import Flask, render_template, request, redirect, url_for, session
from functools import wraps
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# session ke liye secret key
app.secret_key = "change_this_to_any_random_secret"

# ==== MODEL LOAD (tumhare pkl files) ====
# apne file names ke hisaab se rakhna
model = pickle.load(open("random_forest_model.pkl", "rb"))
model_columns = pickle.load(open("model_columns.pkl", "rb"))


# ==== HELPER: login_required decorator ====
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_name" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


# ==== LOGIN ROUTE (first page) ====
@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        if not name or not email or not password:
            error = "Please fill all the fields."
        else:
            # demo: koi actual auth nahi, sab allowed
            session["user_name"] = name
            session["user_email"] = email
            return redirect(url_for("home"))
    return render_template("login.html", error=error)


# ==== HOME PAGE (second page) ====
@app.route("/home")
@login_required
def home():
    return render_template(
        "home.html",
        user_name=session.get("user_name"),
        user_email=session.get("user_email"),
        prediction_text=None,
    )


# ==== PREDICT ROUTE ====
@app.route("/predict", methods=["POST"])
@login_required
def predict():
    # form values read karo
    area = float(request.form["area"])
    bedrooms = int(request.form["bedrooms"])
    bathrooms = int(request.form["bathrooms"])
    stories = int(request.form["stories"])
    parking = int(request.form["parking"])
    mainroad = request.form["mainroad"]
    guestroom = request.form["guestroom"]
    basement = request.form["basement"]
    hotwater = request.form["hotwater"]
    ac = request.form["ac"]
    prefarea = request.form["prefarea"]
    furnishing = request.form["furnishing"]

    # ---- yaha se tumhara feature engineering / model code ----
    data = {
        "area": [area],
        "bedrooms": [bedrooms],
        "bathrooms": [bathrooms],
        "stories": [stories],
        "parking": [parking],
        "mainroad": [mainroad],
        "guestroom": [guestroom],
        "basement": [basement],
        "hotwater_heating": [hotwater],
        "airconditioning": [ac],
        "prefarea": [prefarea],
        "furnishingstatus": [furnishing],
    }

    df = pd.DataFrame(data)
    df = pd.get_dummies(df)
    df = df.reindex(columns=model_columns, fill_value=0)

    prediction = model.predict(df)[0]
    prediction_text = f"₹ {prediction:,.0f}"

    # home page ko dubara render karo with result + user info
    return render_template(
        "home.html",
        prediction_text=prediction_text,
        user_name=session.get("user_name"),
        user_email=session.get("user_email"),
    )


# ==== NEW PROFILE PAGE ROUTE ====
@app.route("/profile")
@login_required
def profile():
    # Render the new profile.html template with user info
    return render_template(
        "profile.html",
        user_name=session.get("user_name"),
        user_email=session.get("user_email"),
    )


# ==== LOGOUT ====
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)