def FriendCount(cursor):
    query_7 = """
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
    cursor.execute(query_7)
    results = cursor.fetchall()

    for row in results:
        user, count = row[0], row[1]
        print(f"{user} has {count} freinds.")