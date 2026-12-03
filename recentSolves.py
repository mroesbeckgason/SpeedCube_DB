

def recentSolves(cursor):
    query_8="""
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
    cursor.execute(query_8)
    results = cursor.fetchall()
    for row in results:
        user, date, cube = row[0], row[1], row[2]
        print(f"{user} last solve was on {date} with a {cube}.")

