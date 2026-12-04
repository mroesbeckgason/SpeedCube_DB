from flask import Flask, request, redirect, url_for, flash, render_template, jsonify
import queries
import datetime
import mysql.connector

app = Flask(__name__)




@app.route("/")
def home():
    solves = queries.listUserTimes(1)
    cube_types = queries.listCubeTypes()
    return render_template("index.html", solves=solves, cube_types=cube_types)





app.secret_key = "dev-only-secret"   # flash() needs this

@app.route("/solves/delete", methods=["POST"])
def delete_solve():
    solve_id = request.form.get("solve_id", type=int)
    if solve_id is None:
        flash("Solve ID must be a number.")
    elif queries.deleteSolve(solve_id):
        flash(f"Solve {solve_id} deleted.")
    else:
        flash(f"No solve with ID {solve_id}.")
    return redirect(url_for("home"))



@app.route("/solves/new", methods=["POST"])
def create_solve():
    cube_id = request.form.get("cube_id", type=int)
    time_ms = request.form.get("time_ms", type=int)
    scramble = request.form.get("scramble")
    penalty = request.form.get("penalty") or None

    try:
        queries.createSolve(1, cube_id, time_ms, scramble, datetime.datetime.now(), penalty)
        flash("Solve saved.")
    except mysql.connector.Error as err:
        flash(f"Error saving solve: {err.msg}")

    return redirect(url_for("home"))



@app.route("/leaderboard/<int:cube_id>")
def leaderboard(cube_id):
    try:
        rows = queries.displayLeaderboard(cube_id)
    except mysql.connector.Error as err:
        return jsonify(error=err.msg), 500
    # Adjust these indexes to match the columns DISPLAY_LEADERBOARD returns
    return jsonify([{"username": r[0], "time_ms": int(r[1])} for r in rows])




if __name__ == "__main__":
    app.run(debug=True)