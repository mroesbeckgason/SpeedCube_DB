import queries
import mysql.connector

def main():
    create_solve(1, 1, 10000, 'WXYZ', '2026-03-15', None)

    # # Fastest times per cube
    # results = queries.listCubesBestTimes()
    # print("fastest times per cube type:")
    # for row in results:
    #     time = f"{int(row[2]) / 1000:.3f}"
    #     print(row[0] + " solved a " + row[1] + " in " + str(time) + "\n")

    # # Fastest times per user
    # results = queries.listPlayersBestTimes()
    # print("fastest player times")
    # for row in results:
    #     name, event, raw_time = row[0], row[1], row[2]
    #     if event is None or raw_time is None:
    #         continue

    #     time = f"{int(raw_time) / 1000:.3f}"
    #     print(f"{name} solved a {event} in {time}\n")

    # # Sub-10 3x3
    # results = queries.underTenOnThree()
    # print("Users who have achieved a time of less than 10 seconds on the 3x3")
    # for row in results:
    #     name, raw_time = row[0], row[1]
    #     time = f"{int(raw_time) / 1000:.3f}"
    #     print(f"{name} solved the 3x3 in {time} seconds.\n")

    # # Friend Count
    # results = queries.friendCount()
    # print("List all users' friend count")
    # for row in results:
    #         user, count = row[0], row[1]
    #         print(f"{user} has {count} freinds.")

    # # Recent Solves
    # results = queries.recentSolves()
    # print("List all users' most recent solve")
    # for row in results:
    #     user, date, cube = row[0], row[1], row[2]
    #     print(f"{user} last solve was on {date} with a {cube}.")

    # # Display all solves
    # results = queries.displaySolves()
    # print("All solves with username, type, time, penalty, and date:")
    # for row in results:
    #     print(row[0] + " solved a " + row[1] +
    #             " in " + str(row[2]) + "ms\nPenalty: " +
    #             str(row[3]) + "\nDate: " + str(row[4]) + "\n")

    # # Fastest solves
    # results = queries.fastestSolves()
    # print("Fastest solve per cube type:")
    # for row in results:
    #     print(row[0] + " solved a " + row[1] +
    #             " the fastest in " + str(row[2]) +
    #             "ms\nPenalty: " + str(row[3]) + "\nDate: "
    #             + str(row[4]) + "\n")

    # # Users that have a solve
    # results = queries.solveUsers()
    # results = [row[0] for row in results]
    # print("Users that have a solve:")
    # #prints all usernames in individual lines
    # #for row in results: print(row)

    # #prints all usernames in a single line
    # print(", ".join(results))

    # delete_solve()

def delete_solve():
    try:
        solve_id = int(input("Solve ID to delete: "))
    except ValueError:
        print("Solve ID must be a number.")
        return

    deleted = queries.deleteSolve(solve_id)
    if deleted:
        print(f"Solve {solve_id} deleted.")
    else:
        print(f"No solve with ID {solve_id}.")


def create_solve(user_id, cube_id, time_ms, scramble, date, penalty):
    try:
        queries.createSolve(user_id, cube_id, time_ms, scramble, date, penalty)
    except mysql.connector.Error as err:
        print(f"Error while creating solve: {err.msg}")
        return
    print("Solve created.")

if __name__ == "__main__":
    main()