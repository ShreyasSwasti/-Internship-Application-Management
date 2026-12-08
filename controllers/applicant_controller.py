from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from controllers.auth_helpers import applicant_required
from models.applicant_model import (
    get_browse_internship_records, get_internships_for_apply_select,
    validate_internship_application_form, insert_internship_application,
    get_applicant_internship_applications,
)
from models.internship_model import get_department_filter_options, get_duration_filter_options
from models.history_model import get_applicant_internship_history, HISTORY_STATUS_OPTIONS

applicant_bp = Blueprint("applicant", __name__)


@applicant_bp.route("/applicant/internships")
@applicant_required
def internships():
    search = request.args.get("search_internship_title", "")
    department = request.args.get("department", "")
    duration = request.args.get("duration", "")
    records = get_browse_internship_records(session["user_id"], search, department, duration)
    return render_template("applicant_internships.html", internships=records,
        department_options=get_department_filter_options(), duration_options=get_duration_filter_options(),
        search=search, department=department, duration=duration)


@applicant_bp.route("/applicant/internships/apply", methods=["GET", "POST"])
@applicant_required
def apply_internship():
    options = get_internships_for_apply_select(session["user_id"])
    if request.method == "POST":
        internship_id = request.form.get("internship_id", "")
        reason = request.form.get("application_reason", "")
        errors = validate_internship_application_form(internship_id, reason, session["user_id"])
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("applicant_application_form.html",
                options=options, internship_id=internship_id, reason=reason)
        insert_internship_application(session["user_id"], int(internship_id), reason)
        flash("Internship application submitted successfully.", "success")
        return redirect(url_for("applicant.applications"))
    return render_template("applicant_application_form.html", options=options,
        internship_id=request.args.get("internship_id", ""), reason="")


@applicant_bp.route("/applicant/applications")
@applicant_required
def applications():
    return render_template("applicant_applications.html",
        applications=get_applicant_internship_applications(session["user_id"]))


@applicant_bp.route("/applicant/history")
@applicant_required
def history():
    date_filter = request.args.get("date", "")
    status = request.args.get("status", "All Status")
    return render_template("applicant_history.html",
        history=get_applicant_internship_history(session["user_id"], date_filter, status),
        status_options=HISTORY_STATUS_OPTIONS, date_filter=date_filter, status_filter=status)