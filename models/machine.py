from extensions import db

class Machine(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(50), nullable=False)
    type = db.Column(db.String(20), nullable=False)  # "washer" / "dryer"