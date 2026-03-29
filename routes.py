from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import Employee
from app import db
from app.utils import is_cyclic

main = Blueprint('main', __name__)


@main.route("/", methods=["GET"])
def index():
    query = Employee.query

    # Поиск
    search = request.args.get("search")
    if search:
        query = query.filter(Employee.full_name.ilike(f"%{search}%"))

    # Сортировка
    sort_by = request.args.get("sort", "id")

    if hasattr(Employee, sort_by):
        query = query.order_by(getattr(Employee, sort_by))

    employees = query.all()

    return render_template("employees.html", employees=employees)


@main.route("/update_manager/<int:emp_id>", methods=["POST"])
def update_manager(emp_id):
    employee = Employee.query.get_or_404(emp_id)
    manager_id = request.form.get("manager_id")

    if not manager_id:
        employee.manager = None
    else:
        manager = Employee.query.get(manager_id)

        if not manager:
            flash("Начальник не найден", "error")
            return redirect(url_for("main.index"))

        if is_cyclic(employee, manager):
            flash("Нельзя создать циклическую связь", "error")
            return redirect(url_for("main.index"))

        employee.manager = manager

    try:
        db.session.commit()
        flash("Начальник обновлен", "success")
    except Exception:
        db.session.rollback()
        flash("Ошибка базы данных", "error")

    return redirect(url_for("main.index"))
