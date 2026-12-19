import performers
import storage


def run():
    choice = ""
    while choice != "0":
        print("          Please select an option")
        print("\n1 Add  2 View  3 Update  4 Delete  0 Back")
        choice = input("Choice: ")
        performer_list = storage.load("performers.json")

        try:
            if choice == "1":
                name = input("Name: ")
                genre = input("Genre: ")
                contact = input("Contact: ")
                performers.add_performer(performer_list, name, genre, contact)
                storage.save("performers.json", performer_list)
                print("Performer added")

            elif choice == "2":
                for performer in performer_list:
                    print(performer["id"], performer["name"],
                          performer["genre"], performer["contact"])

            elif choice == "3":
                performer_id = int(input("ID: "))
                print("Leave blank to keep the current value")
                name = input("Name: ")
                genre = input("Genre: ")
                contact = input("Contact: ")
                performers.update_performer(performer_list, performer_id,
                                            name, genre, contact)
                storage.save("performers.json", performer_list)
                print("Performer updated")

            elif choice == "4":
                performer_id = int(input("ID: "))
                booked = False
                for booking in storage.load("schedule.json"):
                    if booking["performer_id"] == performer_id:
                        booked = True

                if booked:
                    print("Remove this performer's bookings first")
                else:
                    performers.delete_performer(performer_list, performer_id)
                    storage.save("performers.json", performer_list)
                    print("Performer deleted")

            elif choice == "0":
                print("Exiting...")
            
            else:
                print("Invalid choice.")

                
        except ValueError as error:
            print("Error:", error)

run()