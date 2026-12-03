
def listCubesBestTimes(cursor):
    query_4="""
            SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME
            FROM USER AS U
            INNER JOIN SOLVE AS S
            ON U.USER_ID = S.USER_ID
            INNER JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
            INNER JOIN (
               SELECT MIN(TIME) AS MIN_TIME
               FROM SOLVE
               WHERE PENALTY != 'DNF' OR PENALTY IS NULL
               GROUP BY CUBE_ID
            ) AS T ON S.TIME = T.MIN_TIME
            ORDER BY C.CUBE_ID; 
            """
    cursor.execute(query_4)
    results = cursor.fetchall()
    print("fastest times per cube type:")

    for row in results:
        time = f"{int(row[2]) / 1000:.3f}"
        print(row[0] + " solved a " + row[1] + " in " + str(time) + "\n")
