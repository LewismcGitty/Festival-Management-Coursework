def add_performer(performers, name, genre, contact):
    name = name.strip()
    genre = genre.strip()
    contact = contact.strip()

    if not name or not genre or not contact:
        raise ValueError("All performer details are required.")

    new_performer = {
        "id": len(performers) + 1,
        "name": name,
        "genre": genre,
        "contact": contact
    }

    performers.append(new_performer)
    return new_performer
