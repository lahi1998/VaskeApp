from app import app, db
from models.user import User
from models.machine import Machine
from models.reservation import Reservation
from datetime import date

with app.app_context():

    db.create_all()

    # avoid reseeding
    if User.query.first():
        print("Data findes allerede")
        exit()

    # users
    admin = User(username="admin", password="123", role="admin")
    user1 = User(username="user", password="123", role="user")

    db.session.add_all([admin, user1])

    # machines
    machines = []

    for i in range(1, 9):
        machines.append(
            Machine(name=f"Vaskemaskine {i}", type="washer")
        )

    for i in range(1, 5):
        machines.append(
            Machine(name=f"Tørretumbler {i}", type="dryer")
        )

    db.session.add_all(machines)
    db.session.flush()  # ensures machine.id exists before reservations

    # optional: sample reservations (for testing UI)
    sample_reservations = [
        Reservation(
            machine_id=machines[0].id,
            date=date.today(),
            time_slot="07-09"
        ),
        Reservation(
            machine_id=machines[0].id,
            date=date.today(),
            time_slot="09-11"
        ),
        Reservation(
            machine_id=machines[1].id,
            date=date.today(),
            time_slot="13-15"
        ),
    ]

    db.session.add_all(sample_reservations)

    db.session.commit()

    print("Start data oprettet!")