from datetime import datetime

#dependant on stage management, change as needed in future.

def find_record(records, record_id):
    for record in records:
        if record["id"] == record_id:
            return record
    return None



def check_time(time_text):
    time = datetime.strptime(time_text, "%H:%M")
    return time.strftime("%H:%M")



def check_date(date_text):
    date = datetime.strptime(date_text, "%Y-%m-%d")
    return date.strftime("%Y-%m-%d")



def conflict(booking, date, start, end):
    return (
        booking["date"] == date
        and start < booking["end"]
        and booking["start"] < end
    )


                    #may need to change depending on team variables.
def add_booking(schedule, performers, stages, performer_id, stage_id,date, start, end):

    if find_record(performers, performer_id) == None:
        raise ValueError("Performer not found")

    if find_record(stages, stage_id) == None:
        raise ValueError("Stage not found")

    date = check_date(date)
    start = check_time(start)
    end = check_time(end)

    if start >= end:
        raise ValueError("Start time must be before end time")

    new_id = 1

    for booking in schedule:
        if conflict(booking, date, start, end):
            if booking["stage_id"] == stage_id:
                raise ValueError("That stage is already booked")

            if booking["performer_id"] == performer_id:
                raise ValueError("That performer is already booked")

        if booking["id"] >= new_id:
            new_id = booking["id"] + 1

    schedule.append({
        "id": new_id,
        "performer_id": performer_id,
        "stage_id": stage_id,
        "date": date,
        "start": start,
        "end": end
    })

    return schedule[-1]

def get_start(row):
    return row["date"] + " " + row["start"]


def view_schedule(schedule, performers, stages):
    rows = []   
    for booking in schedule:
        performer = find_record(performers, booking["performer_id"])
        stage = find_record(stages, booking["stage_id"])

        if performer == None:
            raise ValueError("Performer not found")

        if stage == None:
            raise ValueError("Stage not found")

        rows.append({
            "Id": booking["id"],
            "date": booking["date"],
            "start": booking["start"],
            "end": booking["end"],
            "performer": performer["name"],
            "genre": performer["genre"],
            "stage": stage["name"],
            "Capacity": stage["capacity"],
            "location": stage["location"]
        })

    return rows


def conflicts_in_schedule(schedule):
    conflicts = []
    for first in schedule:
        for second in schedule:
            if first["id"] < second["id"]:
                same_stage = first["stage_id"] == second["stage_id"]
                same_performer = first["performer_id"] == second["performer_id"]

                overlap = conflict(second, first["date"], first["start"], first["end"])

                if overlap and (same_stage or same_performer):
                    conflicts.append([first["id"], second["id"]])

    return conflicts



def remove_booking(schedule, booking_id):
    booking = find_record(schedule, booking_id)

    if booking == None:
        raise ValueError("Booking not found.")

    schedule.remove(booking)