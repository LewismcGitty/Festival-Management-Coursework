import pytest
import scheduling

@pytest.fixture
def data():
    performers = [
        {"id": 1, "name": "Joes band", "genre": "Rock"},
        {"id": 2, "name": "DJ Kestrel", "genre": "House"}
    ]

    stages = [
        {"id": 1, "name": "The Cavern Club", "capacity": 200, "location": "Liverpool"},
        {"id": 2, "name": "Manchester Arena", "capacity": 23000, "location": "Manchester"}
    ]

    return performers, stages



def book(schedule, performers, stages, performer_id, stage_id, start, end):
    return scheduling.add_booking(schedule, performers, 
        stages, performer_id, stage_id, "2027-07-01", start, end
    )



def test_add_valid_booking(data):
    performers, stages = data
    schedule = []

    booking = book(schedule, performers, stages, 1, 1, "14:00", "15:00")

    assert len(schedule) == 1
    assert booking["performer_id"] == 1
    assert booking["stage_id"] == 1




def test_consecutive_bookings(data):
    performers, stages = data
    schedule = []

    book(schedule, performers, stages, 1, 1, "14:00", "15:00")
    book(schedule, performers, stages, 2, 1, "15:00", "16:00")

    assert len(schedule) == 2



def test_double_booking_stage(data):
    performers, stages = data
    schedule = []

    book(schedule, performers, stages, 1, 1, "14:00", "15:00")

    with pytest.raises(ValueError):
        book(schedule, performers, stages, 2, 1, "14:30", "15:30")



def test_double_booking_performer(data):
    performers, stages = data
    schedule = []

    book(schedule, performers, stages, 1, 1, "14:00", "15:00")

    with pytest.raises(ValueError):
        book(schedule, performers, stages, 1, 2, "14:30", "15:30")



def test_unknown_stage(data):
    performers, stages = data
    schedule = []

    with pytest.raises(ValueError):
        book(schedule, performers, stages, 1, 9, "14:00", "15:00")


def test_unknown_performer(data):
    performers, stages = data
    schedule = []

    with pytest.raises(ValueError):
        book(schedule, performers, stages, 9, 1, "14:00", "15:00")



def test_time_is_correct(data):
    performers, stages = data
    schedule = []
    book(schedule, performers, stages,1, 1, "11:00", "12:00")
    book(schedule, performers, stages, 2, 2, "9:00", "10:00")
    rows = scheduling.view_schedule(schedule, performers, stages)
    assert rows[0]["performer"] == "Joes band"



def test_remove(data):
    performers, stages = data
    schedule = []
    book(schedule, performers, stages, 1, 1, "12:00", "13:00")
    scheduling.remove_booking(schedule, 1)
    assert schedule == []