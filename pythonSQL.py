import os
from dotenv import load_dotenv
load_dotenv()
print(os.getenv("USER_KEY"))

import mysql.connector

conn = mysql.connector.connect(
    host=os.getenv("HOST_KEY"),
    user=os.getenv("USER_KEY"),
    password=os.getenv("PASS_KEY"),
    database=os.getenv("DB_KEY")
)

if conn.is_connected():
    print("Connected to MySQL!\n")

cursor = conn.cursor()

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


def FriendCount(cursor):
    query_7="""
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








# Daniels fucntions 


def displaysolves(cursor):
    query_2 = """
              SELECT U.USERNAME, C.NAME AS CUBE_NAME, S.TIME, S.PENALTY, S.DATE
              FROM `USER` AS U
                       JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
                       JOIN CUBE_TYPE AS C ON C.CUBE_ID = S.CUBE_ID
              ORDER BY C.CUBE_ID, S.TIME 
              """
    cursor.execute(query_2)
    results = cursor.fetchall()
    print("All solves with username, type, time, penalty, and date:")
    for row in results: print(row[0] + " solved a " + row[1] + " in " + str(row[2]) + "ms\nPenalty: " + str(row[3]) + "\nDate: " + str(row[4]) + "\n")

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
              ORDER BY C.CUBE_ID
              """
    cursor.execute(query_3)
    results = cursor.fetchall()
    print("Fastest solve per cube type:")
    for row in results: print(row[0] + " solved a " + row[1] + " the fastest in " + str(row[2]) + "ms\nPenalty: " + str(row[3]) + "\nDate: " + str(row[4]) + "\n")

def solveusers(cursor):
    query_1 = """
              SELECT DISTINCT U.USERNAME
              FROM `USER` AS U
                       JOIN SOLVE AS S ON U.USER_ID = S.USER_ID
              ORDER BY U.USERNAME 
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

recentSolves(cursor)


conn.close()