import mysql.connector
import pythonSQL


def main():
    done = False
    while not done:
        print("Welcome to SpeedCube\nPlease select one of the following options:\n\n"
              "#1 list the best times ever done for each cube type\n"
              "#2 List every user's best time on any cube"
                " If they have no recorded solves, return NULL\n"
              "#3 List all users who have achieved a time on 3x3 of 10 seconds or under. Displays their fastest 3x3 time\n"
              "#4 List the friend count of each user\n"
              "#5 List each user's most recently solved cube type\n"
              "#6 displays all solves including times and penalties\n"
              "#7 fastest solve (Query 1 but includes penalties) for each cube type\n"
              "#8 display all users that have a solve\n"
              "#9 Exit the program")
        val = input("Please enter your choice: ")
        print("\n")

        if val == "1":
            pythonSQL.fastestsolves(pythonSQL.cursor)
        elif val == "2":
            pythonSQL.listPlayersBestTimes(pythonSQL.cursor)
        elif val == "3":
            pythonSQL.UnderTenOnThree(pythonSQL.cursor)
        elif val == "4":
            pythonSQL.FriendCount(pythonSQL.cursor)
        elif val == "5":
            pythonSQL.recentSolves(pythonSQL.cursor)
        elif val == "6":
            pythonSQL.displaysolves(pythonSQL.cursor)
        elif val == "7":
            pythonSQL.fastestsolves(pythonSQL.cursor)
        elif val == "8":
            pythonSQL.solveusers(pythonSQL.cursor)
        elif val == "9":
            done = True
        else:
            print("\033[91mPlease enter a valid input\033[0m")



main()
pythonSQL.conn.close()
