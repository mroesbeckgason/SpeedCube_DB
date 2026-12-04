"""Cube Timer front end. Every database call goes through queries.py."""
import os
from datetime import datetime, timedelta

import mysql.connector
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for

import queries

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-secret")

# There is no login, so the timer page saves solves for this user.
# Set CURRENT_USER_ID in your .env to change it.
CURRENT_USER_ID = int(os.environ.get("CURRENT_USER_ID", "1"))


# ---------------------------------------------------------------- helpers
def format_ms(ms):
    """14532 -> '14.532', 83210 -> '1:23.210'."""
    if ms is None:
        return "—"
    if isinstance(ms, timedelta):
        ms = ms.total_seconds() * 1000
    ms = int(ms)
    minutes, rest = divmod(ms, 60000)
    seconds, millis = divmod(rest, 1000)
    if minutes:
        return f"{minutes}:{seconds:02d}.{millis:03d}"
    return f"{seconds}.{millis:03d}"


def to_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def db_error_text(err):
    return getattr(err, "msg", None) or str(err)


def rows(result, cols):
    """Make every row a dict keyed by column name (db.query may return tuples)."""
    return [r if isinstance(r, dict) else dict(zip(cols, r)) for r in result or []]


def as_tuples(result):
    """index.html reads rows by position."""
    return [tuple(r.values()) if isinstance(r, dict) else tuple(r) for r in result or []]


app.jinja_env.filters["ms"] = format_ms


@app.errorhandler(mysql.connector.Error)
def handle_db_error(err):
    return render_template("error.html", message=db_error_text(err)), 500


# ------------------------------------------------------------------ pages
@app.route("/")
def home():
    return render_template(
        "index.html",
        cube_types=as_tuples(queries.listCubeTypes()),
        solves=as_tuples(queries.listUserTimes(CURRENT_USER_ID)),
    )


@app.route("/leaderboard/<int:cube_id>")
def leaderboard_json(cube_id):
    """Feeds the Leaderboard pop-up on the timer page."""
    data = rows(queries.displayLeaderboard(cube_id), ["USERNAME", "RECORDED_TIME"])
    return jsonify([{"username": r["USERNAME"], "time_ms": int(r["RECORDED_TIME"])} for r in data])


@app.route("/solves/new", methods=["POST"])
def new_solve():
    """Save button on the timer page."""
    try:
        time_ms = to_int(request.form.get("time_ms"))
        cube_id = to_int(request.form.get("cube_id"))
        if not time_ms or time_ms <= 0:
            raise ValueError("Invalid time")
        if not cube_id:
            raise ValueError("Pick a cube type")
        scramble = (request.form.get("scramble") or "").strip() or None
        penalty = request.form.get("penalty") or None
        if penalty not in (None, "+2", "DNF"):
            raise ValueError("Invalid penalty")

        if penalty == "+2":
            time_ms += 2000
        
        queries.createSolve(CURRENT_USER_ID, cube_id, time_ms, scramble, datetime.now(), penalty)
        flash(f"Solve saved: {format_ms(time_ms)}.")
    except ValueError as err:
        flash(str(err))
    except mysql.connector.Error as err:
        flash(f"Database says: {db_error_text(err)}")
    return redirect(url_for("home"))


@app.route("/solves/delete", methods=["POST"])
def delete_solve():
    solve_id = to_int(request.form.get("solve_id"))
    if solve_id:
        queries.deleteSolve(solve_id)
        flash(f"Solve #{solve_id} deleted.")
    return redirect(url_for("home"))


@app.route("/reports")
def reports():
    solve_cols = ["USERNAME", "CUBE_NAME", "TIME", "PENALTY", "DATE"]
    return render_template(
        "reports.html",
        all_solves=rows(queries.displaySolves(), solve_cols),
        fastest=rows(queries.fastestSolves(), solve_cols),
        solvers=rows(queries.solveUsers(), ["USERNAME"]),
        best_cube=rows(queries.listCubesBestTimes(), ["USERNAME", "CUBE_NAME", "TIME"]),
        best_user=rows(queries.listPlayersBestTimes(), ["USERNAME", "CUBE_NAME", "TIME"]),
        sub10=rows(queries.underTenOnThree(), ["USERNAME", "TIME"]),
        friend_counts=rows(queries.friendCount(), ["USERNAME", "FRIEND_COUNT"]),
        latest=rows(queries.recentSolves(), ["USERNAME", "NEWEST_DATE", "NAME"]),
    )

@app.route("/solves/<int:solve_id>/algorithms")
def solve_algorithms(solve_id):
    try:
        data = queries.listSolveAlgorithms(solve_id)
    except mysql.connector.Error as err:
        return jsonify(error=db_error_text(err)), 500
    return jsonify([{"id": r[0], "name": r[1], "notation": r[2], "notes": r[3]} for r in data])


@app.route("/solves/<int:solve_id>/algorithms", methods=["POST"])
def add_solve_algorithm(solve_id):
    body = request.get_json(silent=True) or {}
    algorithm_id = to_int(body.get("algorithm_id"))
    if not algorithm_id:
        return jsonify(error="Pick an algorithm."), 400
    notes = (body.get("notes") or "").strip() or None

    try:
        queries.addSolveAlgorithm(solve_id, algorithm_id, notes)
    except mysql.connector.IntegrityError as err:
        if err.errno == 1062:
            return jsonify(error="That algorithm is already on this solve."), 409
        return jsonify(error=db_error_text(err)), 400
    except mysql.connector.Error as err:
        return jsonify(error=db_error_text(err)), 500
    return jsonify(ok=True), 201


@app.route("/algorithms")
def all_algorithms():
    try:
        data = queries.listAlgorithms()
    except mysql.connector.Error as err:
        return jsonify(error=db_error_text(err)), 500
    return jsonify([{"id": r[0], "name": r[1], "notation": r[2]} for r in data])


if __name__ == "__main__":
    app.run(debug=True)
