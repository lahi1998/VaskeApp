from models.machine import Machine
from models.reservation import Reservation
from extensions import db
from datetime import date

TIME_SLOTS = ["07-09","09-11","11-13","13-15","15-17","17-19"]

def get_all_machines():
    return Machine.query.all()

def get_machine_reservations(machine_id, target_date):
    return Reservation.query.filter_by(
        machine_id=machine_id,
        date=target_date
    ).all()

def reserve_machine(machine_id, time_slot, target_date):
    existing = Reservation.query.filter_by(
        machine_id=machine_id,
        date=target_date,
        time_slot=time_slot
    ).first()

    if existing:
        return False  # already taken

    reservation = Reservation(
        machine_id=machine_id,
        date=target_date,
        time_slot=time_slot
    )

    db.session.add(reservation)
    db.session.commit()
    return True