"""All SQL used by the web app.

solve_users(), all_solves() and fastest_solves() are the web versions of your
solveusers.py, displaysolves.py and fastestsolves.py: same SQL, but they
return rows instead of printing them.
"""
import db

NOT_DNF = "(S.PENALTY IS NULL OR S.PENALTY <> 'DNF')"


# ---------------------------------------------------------------- your three
def solve_users():
    """Usernames that have at least one solve (your solveusers.py)."""
    return db.query(
        """
        SELECT DISTINCT U.USERNAME
        FROM `USER` AS U
                 JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
        ORDER BY U.USERNAME
        """
    )


def all_solves(user_id=None, cube_id=None):
    """Every solve with username, cube, time, penalty, date (your
    displaysolves.py), with optional user / cube filters."""
    sql = """
        SELECT S.SOLVE_ID, U.USERNAME, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
        FROM `USER` AS U
                 JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
                 JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
        WHERE (%s IS NULL OR U.USER_ID = %s)
          AND (%s IS NULL OR C.CUBE_ID = %s)
        ORDER BY C.CUBE_ID, S.TIME
    """
    return db.query(sql, (user_id, user_id, cube_id, cube_id))


def fastest_solves():
    """Fastest solve per cube type (your fastestsolves.py). DNFs are
    excluded so a Did-Not-Finish can never be the record."""
    return db.query(
        f"""
        SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
        FROM SOLVE AS S
                 JOIN `USER` AS U ON U.USER_ID = S.USER_ID
                 JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
                 JOIN (
            SELECT CUBE_ID, MIN(TIME) AS MIN_TIME
            FROM SOLVE AS S
            WHERE {NOT_DNF}
            GROUP BY CUBE_ID
        ) AS T ON S.CUBE_ID = T.CUBE_ID AND S.TIME = T.MIN_TIME
        WHERE {NOT_DNF}
        ORDER BY C.CUBE_ID
        """
    )


# ------------------------------------------------------------------ lookups
def users():
    return db.query("SELECT USER_ID, USERNAME, DISPLAY_NAME FROM `USER` ORDER BY USERNAME")


def user_by_id(user_id):
    return db.query_one("SELECT * FROM `USER` WHERE USER_ID = %s", (user_id,))


def cube_types():
    return db.query("SELECT CUBE_ID, NAME FROM CUBE_TYPE ORDER BY CUBE_ID")


def algorithms(cube_id=None):
    return db.query(
        """
        SELECT A.ALG_ID, A.NAME, A.NOTATION, A.DESCRIPTION,
               C.NAME AS CUBE_NAME, U.USERNAME AS AUTHOR
        FROM ALGORITHM AS A
                 LEFT JOIN CUBE_TYPE AS C ON C.CUBE_ID = A.CUBE_ID
                 LEFT JOIN `USER` AS U ON U.USER_ID = A.USER_ID
        WHERE (%s IS NULL OR A.CUBE_ID = %s)
        ORDER BY A.NAME
        """,
        (cube_id, cube_id),
    )


def counts():
    return db.query_one(
        """
        SELECT (SELECT COUNT(*) FROM `USER`) AS users,
               (SELECT COUNT(*) FROM SOLVE) AS solves,
               (SELECT COUNT(*) FROM ALGORITHM) AS algorithms,
               (SELECT COUNT(*) FROM FRIEND_REQUEST WHERE STATUS = 'ACCEPTED') AS friendships
        """
    )


# ------------------------------------------------------------ leaderboard
def leaderboard(cube_id, limit):
    """Calls the DISPLAY_LEADERBOARD stored procedure."""
    return db.call_proc("DISPLAY_LEADERBOARD", (cube_id, limit))


# ---------------------------------------------------------------- profile
def user_solves(user_id):
    return db.query(
        """
        SELECT S.SOLVE_ID, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
        FROM SOLVE AS S JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
        WHERE S.USER_ID = %s
        ORDER BY S.DATE DESC
        """,
        (user_id,),
    )


def user_algorithms(user_id):
    return db.query(
        """
        SELECT A.NAME, A.NOTATION, A.DESCRIPTION, C.NAME AS CUBE_NAME
        FROM ALGORITHM AS A LEFT JOIN CUBE_TYPE AS C ON C.CUBE_ID = A.CUBE_ID
        WHERE A.USER_ID = %s
        ORDER BY A.NAME
        """,
        (user_id,),
    )


def solve_algorithms(user_id):
    """Algorithms used in each of a user's solves (ALG_USAGE)."""
    return db.query(
        """
        SELECT AU.SOLVE_ID, A.NAME, AU.NOTES
        FROM ALG_USAGE AS AU
                 JOIN ALGORITHM AS A ON A.ALG_ID = AU.ALG_ID
                 JOIN SOLVE AS S ON S.SOLVE_ID = AU.SOLVE_ID
        WHERE S.USER_ID = %s
        """,
        (user_id,),
    )


def friend_count(user_id):
    row = db.query_one(
        """
        SELECT COUNT(*) AS n FROM FRIEND_REQUEST
        WHERE STATUS = 'ACCEPTED' AND (REQUESTER_ID = %s OR RECIPIENT_ID = %s)
        """,
        (user_id, user_id),
    )
    return row["n"]


# ---------------------------------------------------------------- friends
def friends_of(user_id):
    """Accepted friends in either direction."""
    return db.query(
        """
        SELECT U.USER_ID, U.USERNAME, U.DISPLAY_NAME
        FROM FRIEND_REQUEST AS F
                 JOIN `USER` AS U
                      ON U.USER_ID = IF(F.REQUESTER_ID = %s, F.RECIPIENT_ID, F.REQUESTER_ID)
        WHERE F.STATUS = 'ACCEPTED' AND (F.REQUESTER_ID = %s OR F.RECIPIENT_ID = %s)
        ORDER BY U.USERNAME
        """,
        (user_id, user_id, user_id),
    )


def incoming_requests(user_id):
    return db.query(
        """
        SELECT U.USER_ID AS REQUESTER_ID, U.USERNAME
        FROM FRIEND_REQUEST AS F JOIN `USER` AS U ON U.USER_ID = F.REQUESTER_ID
        WHERE F.RECIPIENT_ID = %s AND F.STATUS = 'PENDING'
        ORDER BY U.USERNAME
        """,
        (user_id,),
    )


def outgoing_requests(user_id):
    return db.query(
        """
        SELECT U.USERNAME, F.STATUS
        FROM FRIEND_REQUEST AS F JOIN `USER` AS U ON U.USER_ID = F.RECIPIENT_ID
        WHERE F.REQUESTER_ID = %s
        ORDER BY U.USERNAME
        """,
        (user_id,),
    )


def send_friend_request(requester_id, recipient_id):
    """Plain INSERT -- the NO_SELF_FRIENDS trigger rejects self-requests."""
    db.execute(
        "INSERT INTO FRIEND_REQUEST (REQUESTER_ID, RECIPIENT_ID, STATUS) VALUES (%s, %s, 'PENDING')",
        (requester_id, recipient_id),
    )


def accept_request(requester_id, recipient_id):
    """Calls the ACCEPT_REQUEST stored procedure."""
    db.call_proc("ACCEPT_REQUEST", (requester_id, recipient_id))


# --------------------------------------------------------------- writing
def add_solve(user_id, cube_id, time_ms, scramble, penalty, alg_ids, notes):
    """Insert a SOLVE and its ALG_USAGE rows in one transaction."""
    with db.transaction() as cur:
        cur.execute(
            """
            INSERT INTO SOLVE (USER_ID, CUBE_ID, TIME, SCRAMBLE, DATE, PENALTY)
            VALUES (%s, %s, %s, %s, NOW(), %s)
            """,
            (user_id, cube_id, time_ms, scramble, penalty),
        )
        solve_id = cur.lastrowid
        for alg_id in alg_ids:
            cur.execute(
                "INSERT INTO ALG_USAGE (ALG_ID, SOLVE_ID, NOTES) VALUES (%s, %s, %s)",
                (alg_id, solve_id, notes),
            )
        return solve_id


def add_algorithm(user_id, name, notation, description, cube_id):
    return db.execute(
        """
        INSERT INTO ALGORITHM (USER_ID, NAME, NOTATION, DESCRIPTION, CUBE_ID)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (user_id, name, notation, description, cube_id),
    )


def delete_solve(solve_id):
    db.execute(
        "DELETE FROM ALG_USAGE WHERE SOLVE_ID = %s",
        (solve_id,),
    )
    return db.execute(
        "DELETE FROM SOLVE WHERE SOLVE_ID = %s",
        (solve_id,),
    )


# ---------------------------------------------------------------- reports
def report_best_per_cube():
    return db.query(
        f"""
        SELECT C.NAME AS CUBE_NAME, U.USERNAME, S.TIME
        FROM SOLVE AS S
                 JOIN `USER` AS U ON U.USER_ID = S.USER_ID
                 JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
                 JOIN (SELECT CUBE_ID, MIN(TIME) AS MIN_TIME
                       FROM SOLVE AS S WHERE {NOT_DNF}
                       GROUP BY CUBE_ID) AS T
                      ON T.CUBE_ID = S.CUBE_ID AND T.MIN_TIME = S.TIME
        WHERE {NOT_DNF}
        ORDER BY C.CUBE_ID
        """
    )


def report_best_per_user():
    return db.query(
        f"""
        SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME
        FROM `USER` AS U
                 LEFT JOIN (SELECT USER_ID, MIN(TIME) AS MIN_TIME
                            FROM SOLVE AS S WHERE {NOT_DNF}
                            GROUP BY USER_ID) AS T ON T.USER_ID = U.USER_ID
                 LEFT JOIN SOLVE AS S
                           ON S.USER_ID = U.USER_ID AND S.TIME = T.MIN_TIME AND {NOT_DNF}
                 LEFT JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
        ORDER BY U.USER_ID
        """
    )


def report_sub10_3x3():
    return db.query(
        f"""
        SELECT U.USERNAME, MIN(S.TIME) AS TIME
        FROM SOLVE AS S
                 JOIN `USER` AS U ON U.USER_ID = S.USER_ID
                 JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
        WHERE C.NAME = '3x3' AND {NOT_DNF}
        GROUP BY U.USER_ID, U.USERNAME
        HAVING MIN(S.TIME) <= 10000
        ORDER BY TIME
        """
    )


def report_friend_counts():
    return db.query(
        """
        SELECT U.USERNAME, COALESCE(F.N, 0) AS FRIEND_COUNT
        FROM `USER` AS U
                 LEFT JOIN (SELECT USER_ID, COUNT(*) AS N
                            FROM (SELECT REQUESTER_ID AS USER_ID FROM FRIEND_REQUEST WHERE STATUS = 'ACCEPTED'
                                  UNION ALL
                                  SELECT RECIPIENT_ID FROM FRIEND_REQUEST WHERE STATUS = 'ACCEPTED') AS X
                            GROUP BY USER_ID) AS F ON F.USER_ID = U.USER_ID
        ORDER BY FRIEND_COUNT DESC, U.USERNAME
        """
    )


def report_latest_cube():
    return db.query(
        """
        SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.DATE
        FROM `USER` AS U
                 JOIN (SELECT USER_ID, MAX(DATE) AS NEWEST_DATE
                       FROM SOLVE GROUP BY USER_ID) AS D ON D.USER_ID = U.USER_ID
                 JOIN SOLVE AS S ON S.USER_ID = D.USER_ID AND S.DATE = D.NEWEST_DATE
                 JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
        ORDER BY U.USERNAME
        """
    )
