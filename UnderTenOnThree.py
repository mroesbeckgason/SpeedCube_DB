
def UnderTenOnThree(cursor):
    query_6="""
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
    cursor.execute(query_6)
    results = cursor.fetchall()
    print("Users who have achieved a time of less than 10 seconds on the 3x3")

    for row in results:
        name, raw_time = row[0], row[1]
        time = f"{int(raw_time) / 1000:.3f}"
        print(f"{name} solved the 3x3 in {time} seconds.\n")