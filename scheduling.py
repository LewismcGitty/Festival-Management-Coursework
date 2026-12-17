from datetime import datetime


def find_record(records, record_id):
    for record in records:
        if record["id"] == record_id:
            return record
    return None