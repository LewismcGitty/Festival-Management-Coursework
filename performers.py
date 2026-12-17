
def find_performer(performers, performer_id):
    for performer in performers:
        if performer["id"] == performer_id:
            return performer
    return None


def add_performer(performers, name, genre, contact):
    if name == "" or genre == "" or contact == "":
        raise ValueError("Please fill in every field")

    new_id = 1
    for performer in performers:
        if performer["id"] >= new_id:
            new_id = performer["id"] + 1

    performer = {
        "id": new_id,
        "name": name,
        "genre": genre,
        "contact": contact
    }

    performers.append(performer)
    return performer


def update_performer(performers, performer_id, name, genre, contact):
    performer = find_performer(performers, performer_id)

    if performer == None:
        raise ValueError("Performer not found")

    if name != "":
        performer["name"] = name
    if genre != "":
        performer["genre"] = genre
    if contact != "":
        performer["contact"] = contact


def delete_performer(performers, performer_id):
    performer = find_performer(performers, performer_id)

    if performer == None:
        raise ValueError("Performer not found")

    performers.remove(performer)
