from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import Employee, db
from utils import is_cyclic

main = Blueprint('main', __name__)


@main.route("/", methods=["GET"])
def index():
    query = Employee.query

    search = request.args.get("search")
    if search:
        query = query.filter(Employee.full_name.ilike(f"%{search}%"))

    sort_by = request.args.get("sort", "id")
    if hasattr(Employee, sort_by):
        query = query.order_by(getattr(Employee, sort_by))

    employees = query.all()

    return render_template("employees.html", employees=employees)


@main.route("/update_manager/<int:emp_id>", methods=["POST"])
def update_manager(emp_id):
    employee = Employee.query.get_or_404(emp_id)
    manager_id = request.form.get("manager_id")

    if manager_id:
        manager = Employee.query.get(manager_id)

        if not manager:
            flash("Начальник не найден")
            return redirect(url_for("main.index"))

        if is_cyclic(employee, manager):
            flash("Циклическая связь запрещена")
            return redirect(url_for("main.index"))

        employee.manager = manager
    else:
        employee.manager = None

    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        flash("Ошибка базы данных")

    return redirect(url_for("main.index"))
