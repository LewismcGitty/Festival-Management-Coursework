from datetime import datetime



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



def is_clash(booking, date, start, end):
    return (
        booking["date"] == date
        and start < booking["end"]
        and booking["start"] < end
    )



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
        if is_clash(booking, date, start, end):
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