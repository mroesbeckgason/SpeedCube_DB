def displaysolves(cursor):
    query_2 = """
              SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
              FROM `USER` AS U
                       JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
                       JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
              ORDER BY C.CUBE_ID, S.TIME \
              """
    cursor.execute(query_2)
    results = cursor.fetchall()
    print("All solves with username, type, time, penalty, and date:")
    for row in results:
        print(row[0] + " solved a " + row[1] + " in " + str(row[2]) + "ms\nPenalty: " + str(row[3]) + "\nDate: " + str(row[4]) + "\n")