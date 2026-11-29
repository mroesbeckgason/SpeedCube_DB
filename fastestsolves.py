def fastestsolves(cursor):
    query_3 = """
              SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
              FROM SOLVE AS S
                       JOIN `USER` AS U ON U.USER_ID = S.USER_ID
                       JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
                       JOIN (
                  SELECT CUBE_ID, MIN(TIME) AS MIN_TIME
                  FROM SOLVE
                  GROUP BY CUBE_ID
              ) AS T ON S.CUBE_ID = T.CUBE_ID AND S.TIME = T.MIN_TIME
              ORDER BY C.CUBE_ID \
              """
    cursor.execute(query_3)
    results = cursor.fetchall()
    print("Fastest solve per cube type:")
    for row in results: print(row[0] + " solved a " + row[1] + " the fastest in " + str(row[2]) + "ms\nPenalty: " + str(row[3]) + "\nDate: " + str(row[4]) + "\n")