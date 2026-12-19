from copy import error

import scheduling
import storage


def run():
    choice = ""
    while choice != "0":
        print("          Please select an option")
        print("\n 1-Assign 2-View 3-Check_Conflicts 4-Delete 0-Back")
        choice = input("Choice: ")
        schedule = storage.load("schedule.json")
        performers = storage.load("performers.json")
        stages = storage.load("stages.json")

        try:

            if choice == "1":
                for performer in performers:
                    print(performer["id"], performer["name"], performer["genre"])
                performer_id = int(input("Performer ID: "))

                #may need to change depending on team variables.
                for stage in stages:
                    print(stage["id"], stage["name"], stage["capacity"], stage["location"])
                    
                stage_id = int(input("Stage ID: "))
                date = input("Date (YYYY-MM-DD): ")
                start = input("Start time (HH:MM): ")
                end = input("End time (HH:MM): ")
                scheduling.add_booking(schedule, performers, stages, performer_id, stage_id, date, start, end)
                storage.save("schedule.json", schedule)
                        
                print("Booking added")

            elif choice == "2":
                for row in scheduling.view_schedule(schedule, performers, stages):
                    print(row["Id"], row["date"], row["start"], row["end"], row["performer"],
                            row["genre"], " on ", row["stage"], "max capacity",row["Capacity"], row["location"]) #error here to work on. Run program to find it.


            elif choice == "3":
                conflict = scheduling.conflicts_in_schedule(schedule)
                for pair in conflict:
                    print("Booking", pair[0], "Conflicts with booting", pair[1])
                if len(conflict) == 0:
                    print("No conflicts found")


            elif choice == "4":
                booking_id = int(input("Booking ID: "))
                scheduling.remove_booking(schedule, booking_id)
                storage.save("schedule.json", schedule)
                print("Booking deleted")

            elif choice == "0":
                print("Exiting...")

            else:
             print("Invalid choice.")

        except ValueError as error:
            print("Error:", error)


run()