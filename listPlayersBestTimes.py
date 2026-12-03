def listPlayersBestTimes(cursor):
    query_5="""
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
    cursor.execute(query_5)
    results = cursor.fetchall()
    print("fastest player times")

    for row in results:
        name, event, raw_time = row[0], row[1], row[2]
        if event is None or raw_time is None:
            continue

        time = f"{int(raw_time) / 1000:.3f}"
        print(f"{name} solved a {event} in {time}\n")