import db

def listCubesBestTimes():
    sql = """
        SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME
        FROM SOLVE AS S
        INNER JOIN USER AS U ON U.USER_ID = S.USER_ID
        INNER JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
        INNER JOIN (
            SELECT CUBE_ID, MIN(TIME) AS MIN_TIME
            FROM SOLVE
            WHERE PENALTY IS NULL OR PENALTY != 'DNF'
            GROUP BY CUBE_ID
        ) AS T ON S.CUBE_ID = T.CUBE_ID AND S.TIME = T.MIN_TIME
        WHERE S.PENALTY IS NULL OR S.PENALTY != 'DNF'
        ORDER BY C.CUBE_ID
    """
    return db.query(sql, ())

def listPlayersBestTimes():
    sql = """
            SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME
            FROM USER AS U
            LEFT OUTER JOIN SOLVE AS S
            ON U.USER_ID = S.USER_ID
            LEFT OUTER JOIN CUBE_TYPE AS C
            ON S.CUBE_ID = C.CUBE_ID
            LEFT OUTER JOIN (
               SELECT MIN(TIME) AS MIN_TIME
               FROM SOLVE
               WHERE PENALTY != 'DNF' OR PENALTY IS NULL
               GROUP BY USER_ID
            ) AS T ON S.TIME = T.MIN_TIME
            ORDER BY U.USER_ID;
            """
    return db.query(sql, ())

def underTenOnThree():
    sql = """
            SELECT U.USERNAME, S.TIME
            FROM USER AS U
            INNER JOIN SOLVE AS S
            ON U.USER_ID = S.USER_ID
            INNER JOIN (
                SELECT MIN(TIME) AS MIN_TIME
                FROM SOLVE AS S
                INNER JOIN CUBE_TYPE AS C
                ON S.CUBE_ID = C.CUBE_ID
                WHERE (PENALTY != 'DNF' OR PENALTY IS NULL) AND C.NAME = '3x3'
                GROUP BY USER_ID
                HAVING MIN(TIME) <= 10000
            ) AS T ON S.TIME = T.MIN_TIME
            ORDER BY T.MIN_TIME;
            """
    return db.query(sql)

def friendCount():
    sql = """
            SELECT U.USERNAME, SUM(FRIEND_COUNT) AS FRIEND_COUNT
            FROM USER AS U
            INNER JOIN (
                SELECT F.REQUESTER_ID, COUNT(F.REQUESTER_ID) AS FRIEND_COUNT
                FROM FRIEND_REQUEST AS F
                WHERE STATUS = 'ACCEPTED'
                GROUP BY REQUESTER_ID
            
                UNION
            
                SELECT F.RECIPIENT_ID, COUNT(F.RECIPIENT_ID)
                FROM FRIEND_REQUEST AS F
                WHERE STATUS = 'ACCEPTED'
                GROUP BY RECIPIENT_ID
            ) AS F ON F.REQUESTER_ID = U.USER_ID
            GROUP BY U.USER_ID
            ORDER BY U.USER_ID;
            """
    return db.query(sql)

def recentSolves():
    sql = """
            SELECT U.USERNAME, S.DATE AS NEWEST_DATE, C.NAME
            FROM USER AS U
            INNER JOIN (
                SELECT USER_ID, MAX(DATE) AS NEWEST_DATE
                FROM SOLVE
                GROUP BY USER_ID
            ) AS D ON U.USER_ID = D.USER_ID
            INNER JOIN SOLVE AS S
                ON S.USER_ID = D.USER_ID AND S.DATE = D.NEWEST_DATE
            INNER JOIN CUBE_TYPE AS C
                ON C.CUBE_ID = S.CUBE_ID;
            """
    return db.query(sql)

def displaySolves():
    sql = """
              SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
              FROM `USER` AS U
                       JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
                       JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
              ORDER BY C.CUBE_ID, S.TIME 
              """
    return db.query(sql)

def fastestSolves():
    sql = """
              SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
              FROM SOLVE AS S
                       JOIN `USER` AS U ON U.USER_ID = S.USER_ID
                       JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
                       JOIN (
                  SELECT CUBE_ID, MIN(TIME) AS MIN_TIME
                  FROM SOLVE
                  GROUP BY CUBE_ID
              ) AS T ON S.CUBE_ID = T.CUBE_ID AND S.TIME = T.MIN_TIME
              ORDER BY C.CUBE_ID
              """
    return db.query(sql)

def solveUsers():
    sql = """
              SELECT DISTINCT U.USERNAME
              FROM `USER` AS U
                       JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
              ORDER BY U.USERNAME 
              """
    return db.query(sql)

def deleteSolve(solve_id):
    sql = "DELETE FROM SOLVE WHERE SOLVE_ID = %s"
    return db.execute(sql, (solve_id,))

def createSolve(user_id, cube_id, time_ms, scramble, date, penalty):
    sql = """
        INSERT INTO SOLVE (USER_ID, CUBE_ID, `TIME`, SCRAMBLE, `DATE`, PENALTY)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    return db.execute(sql, (user_id, cube_id, time_ms, scramble, date, penalty))

def listUserTimes(user_id):
    sql = """
            SELECT C.NAME, S.TIME, S.SCRAMBLE, S.DATE, S.PENALTY, S.SOLVE_ID
            FROM SOLVE AS S
            INNER JOIN CUBE_TYPE AS C
            ON C.CUBE_ID = S.CUBE_ID
            WHERE USER_ID = %s
            ORDER BY DATE DESC
            """
    return db.query(sql, (user_id,))

def listCubeTypes():
    sql = """
        SELECT * FROM CUBE_TYPE
    """
    return db.query(sql, ())

def displayLeaderboard(cube_id):
    sql = """
        CALL DISPLAY_LEADERBOARD(%s, 10)
    """
    return db.query(sql, (cube_id,))

def listSolveAlgorithms(solve_id):
    sql = """
        SELECT A.ALG_ID, A.NAME, A.NOTATION, AU.NOTES
        FROM ALGORITHM AS A
        INNER JOIN ALG_USAGE AS AU
        ON AU.ALG_ID = A.ALG_ID
        WHERE AU.SOLVE_ID = %s
        ORDER BY A.NAME
    """
    return db.query(sql, (solve_id,))

def listAlgorithms():
    sql = "SELECT ALG_ID, NAME, NOTATION FROM ALGORITHM ORDER BY NAME"
    return db.query(sql, ())

def addSolveAlgorithm(solve_id, algorithm_id, notes=None):
    sql = "INSERT INTO ALG_USAGE (SOLVE_ID, ALG_ID, NOTES) VALUES (%s, %s, %s)"
    return db.execute(sql, (solve_id, algorithm_id, notes,))