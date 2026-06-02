from extensions import db

class Reservation(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    machine_id = db.Column(db.Integer, db.ForeignKey("machine.id"), nullable=False)

    date = db.Column(db.Date, nullable=False)  # same-day booking logic
    time_slot = db.Column(db.String(10), nullable=False)  # "07-09"

    machine = db.relationship("Machine", backref=db.backref("reservations", cascade="all, delete")
)