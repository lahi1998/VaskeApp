from flask import Blueprint, render_template, redirect, session, url_for, request
from datetime import date
from models.machine import Machine
from models.reservation import Reservation
from services.machine_service import get_all_machines, reserve_machine
from extensions import db

machine_bp = Blueprint("machine", __name__)

@machine_bp.route("/machines")
def show_machines():
    machines = get_all_machines()

    today = date.today()

    reservations = Reservation.query.filter_by(date=today).all()

    booked = {}
    for r in reservations:
        booked.setdefault(r.machine_id, set()).add(r.time_slot)

    return render_template(
        "reserve_machine.html",
        machines=machines,
        booked=booked
    )

@machine_bp.route("/reserve/<int:id>", methods=["POST"])
def reserve(id):
    time_slot = request.form.get("time_slot")
    today = date.today()

    reserve_machine(id, time_slot, today)
    # After reserving, redirect back to the machines page to see the updated status.
    return redirect(url_for("machine.show_machines"))


@machine_bp.route("/dashboard")
def return_dashboard():

        if session.get("role") == "admin":
            return redirect(url_for("admin.dashboard"))

        elif session.get("role") == "user":
            return redirect(url_for("user.dashboard"))


#Admin function crud
@machine_bp.route("/admin/machines")
def crud_machine():
    machines = get_all_machines()
    return render_template("crud_machine.html", machines=machines)

@machine_bp.route("/admin/machines/create", methods=["POST"])
def create_machine():
    name = request.form.get("name")
    type_ = request.form.get("type")

    new_machine = Machine(name=name, type=type_)
    db.session.add(new_machine)
    db.session.commit()

    return redirect(url_for("machine.crud_machine"))


# UPDATE
@machine_bp.route("/admin/machines/update/<int:id>", methods=["POST"])
def update_machine(id):
    machine = Machine.query.get_or_404(id)

    machine.name = request.form.get("name")
    machine.type = request.form.get("type")

    db.session.commit()

    return redirect(url_for("machine.crud_machine"))


# DELETE
@machine_bp.route("/admin/machines/delete/<int:id>", methods=["POST"])
def delete_machine(id):
    machine = Machine.query.get_or_404(id)

    db.session.delete(machine)
    db.session.commit()

    return redirect(url_for("machine.crud_machine"))