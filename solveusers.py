def solveusers(cursor):
    query_1 = """
              SELECT DISTINCT U.USERNAME
              FROM `USER` AS U
                       JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
              ORDER BY U.USERNAME \
              """
    cursor.execute(query_1)
    results = cursor.fetchall()
    #convert results from list of tuples containing strings to list of strings
    results = [row[0] for row in results]
    print("Users that have a solve:")
    #prints all usernames in individual lines
    #for row in results: print(row)

    #prints all usernames in a single line
    print(", ".join(results))