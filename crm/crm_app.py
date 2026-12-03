"""
CRM (Customer Relationship Management) Application
Built with Flask + SQLAlchemy + Flask-Login

Features:
  - Contacts management (leads, customers, prospects)
  - Company / account management
  - Deals / pipeline tracking (Kanban-style stages)
  - Activities & notes (calls, meetings, emails, tasks)
  - Tags & filtering
  - Dashboard with KPIs and charts (pure JS, no extra deps)
  - Role-based access: admin, sales_manager, sales_rep
"""

import os
import uuid
from datetime import datetime, date
from functools import wraps

from dotenv import load_dotenv
from flask import (
    Flask, render_template, redirect, url_for, request,
    flash, abort, jsonify, Blueprint
)
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager, UserMixin, login_user, logout_user,
    login_required, current_user
)
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "crm-dev-secret-change-me")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "CRM_DATABASE_URL", "sqlite:///crm.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message_category = "info"


# ─────────────────────────── MODELS ───────────────────────────

class CRMUser(UserMixin, db.Model):
    __tablename__ = "crm_user"
    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(100), nullable=False)
    email         = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role          = db.Column(db.String(30), nullable=False, default="sales_rep")
    # sales_rep | sales_manager | admin
    avatar_url    = db.Column(db.String(300), nullable=True)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)
    is_active_user = db.Column(db.Boolean, default=True, nullable=False)

    deals      = db.relationship("Deal", backref="owner", lazy="dynamic",
                                 foreign_keys="Deal.owner_id")
    activities = db.relationship("Activity", backref="created_by_user", lazy="dynamic",
                                 foreign_keys="Activity.created_by")

    def set_password(self, pw): self.password_hash = generate_password_hash(pw)
    def check_password(self, pw): return check_password_hash(self.password_hash, pw)

    @property
    def initials(self):
        parts = self.name.split()
        return (parts[0][0] + parts[-1][0]).upper() if len(parts) > 1 else parts[0][:2].upper()


# Many-to-many: Contact ↔ Tag
contact_tags = db.Table(
    "contact_tags",
    db.Column("contact_id", db.Integer, db.ForeignKey("contact.id"), primary_key=True),
    db.Column("tag_id",     db.Integer, db.ForeignKey("tag.id"),     primary_key=True),
)

# Many-to-many: Company ↔ Tag
company_tags = db.Table(
    "company_tags",
    db.Column("company_id", db.Integer, db.ForeignKey("company.id"), primary_key=True),
    db.Column("tag_id",     db.Integer, db.ForeignKey("tag.id"),     primary_key=True),
)


class Tag(db.Model):
    __tablename__ = "tag"
    id    = db.Column(db.Integer, primary_key=True)
    name  = db.Column(db.String(50), unique=True, nullable=False)
    color = db.Column(db.String(20), default="#6366f1")


class Company(db.Model):
    __tablename__ = "company"
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(150), nullable=False)
    website     = db.Column(db.String(300), nullable=True)
    industry    = db.Column(db.String(100), nullable=True)
    employee_count = db.Column(db.Integer, nullable=True)
    phone       = db.Column(db.String(40), nullable=True)
    address     = db.Column(db.String(300), nullable=True)
    notes       = db.Column(db.Text, nullable=True)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    tags     = db.relationship("Tag", secondary=company_tags, backref="companies")
    contacts = db.relationship("Contact", backref="company", lazy="dynamic")
    deals    = db.relationship("Deal", backref="company", lazy="dynamic")


class Contact(db.Model):
    __tablename__ = "contact"
    id         = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80), nullable=False)
    last_name  = db.Column(db.String(80), nullable=False)
    email      = db.Column(db.String(150), nullable=True, index=True)
    phone      = db.Column(db.String(40), nullable=True)
    job_title  = db.Column(db.String(100), nullable=True)
    company_id = db.Column(db.Integer, db.ForeignKey("company.id"), nullable=True)
    status     = db.Column(db.String(30), nullable=False, default="lead")
    # lead | prospect | customer | churned
    source     = db.Column(db.String(60), nullable=True)
    # website | referral | cold_outreach | event | social | other
    notes      = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    owner_id   = db.Column(db.Integer, db.ForeignKey("crm_user.id"), nullable=True)

    tags       = db.relationship("Tag", secondary=contact_tags, backref="contacts")
    owner      = db.relationship("CRMUser", backref="owned_contacts", foreign_keys=[owner_id])
    deals      = db.relationship("Deal", backref="contact", lazy="dynamic")
    activities = db.relationship("Activity", backref="contact", lazy="dynamic",
                                 cascade="all, delete-orphan")

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def initials(self):
        return (self.first_name[0] + self.last_name[0]).upper()

    STATUS_COLORS = {
        "lead":      "#f59e0b",
        "prospect":  "#3b82f6",
        "customer":  "#10b981",
        "churned":   "#ef4444",
    }

    @property
    def status_color(self):
        return self.STATUS_COLORS.get(self.status, "#6b7280")


# Pipeline stages (ordered)
PIPELINE_STAGES = [
    "New",
    "Qualified",
    "Proposal",
    "Negotiation",
    "Closed Won",
    "Closed Lost",
]


class Deal(db.Model):
    __tablename__ = "deal"
    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(180), nullable=False)
    value       = db.Column(db.Float, nullable=False, default=0.0)
    currency    = db.Column(db.String(10), nullable=False, default="USD")
    stage       = db.Column(db.String(50), nullable=False, default="New")
    probability = db.Column(db.Integer, nullable=False, default=20)  # 0-100 %
    close_date  = db.Column(db.Date, nullable=True)
    contact_id  = db.Column(db.Integer, db.ForeignKey("contact.id"), nullable=True)
    company_id  = db.Column(db.Integer, db.ForeignKey("company.id"), nullable=True)
    owner_id    = db.Column(db.Integer, db.ForeignKey("crm_user.id"), nullable=True)
    description = db.Column(db.Text, nullable=True)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    activities = db.relationship("Activity", backref="deal", lazy="dynamic",
                                 cascade="all, delete-orphan")

    STAGE_COLORS = {
        "New":          "#6366f1",
        "Qualified":    "#f59e0b",
        "Proposal":     "#3b82f6",
        "Negotiation":  "#ec4899",
        "Closed Won":   "#10b981",
        "Closed Lost":  "#ef4444",
    }

    @property
    def stage_color(self):
        return self.STAGE_COLORS.get(self.stage, "#6b7280")

    @property
    def formatted_value(self):
        return f"{self.currency} {self.value:,.2f}"

    @property
    def is_closed(self):
        return self.stage in ("Closed Won", "Closed Lost")


class Activity(db.Model):
    __tablename__ = "activity"
    id          = db.Column(db.Integer, primary_key=True)
    type        = db.Column(db.String(30), nullable=False, default="note")
    # note | call | email | meeting | task
    subject     = db.Column(db.String(200), nullable=False)
    body        = db.Column(db.Text, nullable=True)
    due_date    = db.Column(db.DateTime, nullable=True)
    completed   = db.Column(db.Boolean, default=False, nullable=False)
    contact_id  = db.Column(db.Integer, db.ForeignKey("contact.id"), nullable=True)
    deal_id     = db.Column(db.Integer, db.ForeignKey("deal.id"), nullable=True)
    created_by  = db.Column(db.Integer, db.ForeignKey("crm_user.id"), nullable=False)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    TYPE_ICONS = {
        "note":    "📝",
        "call":    "📞",
        "email":   "✉️",
        "meeting": "📅",
        "task":    "✅",
    }

    @property
    def icon(self):
        return self.TYPE_ICONS.get(self.type, "📌")


# ─────────────────────────── AUTH HELPERS ───────────────────────────

@login_manager.user_loader
def load_user(uid):
    return db.session.get(CRMUser, int(uid))


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if current_user.role not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


# ─────────────────────────── DASHBOARD ───────────────────────────

@app.route("/")
@login_required
def dashboard():
    total_contacts = Contact.query.count()
    total_companies = Company.query.count()
    total_deals = Deal.query.count()
    open_deals  = Deal.query.filter(~Deal.stage.in_(["Closed Won", "Closed Lost"])).count()
    won_value   = db.session.query(
        db.func.coalesce(db.func.sum(Deal.value), 0)
    ).filter_by(stage="Closed Won").scalar() or 0

    # Pipeline funnel data
    pipeline_data = []
    for stage in PIPELINE_STAGES:
        count = Deal.query.filter_by(stage=stage).count()
        value = db.session.query(
            db.func.coalesce(db.func.sum(Deal.value), 0)
        ).filter_by(stage=stage).scalar() or 0
        pipeline_data.append({"stage": stage, "count": count, "value": value})

    # Recent activities
    recent_activities = (
        Activity.query
        .order_by(Activity.created_at.desc())
        .limit(10).all()
    )

    # Monthly deal values (last 6 months) – simple raw query
    monthly_won = db.session.execute(db.text(
        "SELECT strftime('%Y-%m', created_at) as mo, SUM(value) "
        "FROM deal WHERE stage='Closed Won' "
        "GROUP BY mo ORDER BY mo DESC LIMIT 6"
    )).fetchall()
    monthly_won = list(reversed(monthly_won))

    # Upcoming tasks
    today = datetime.utcnow()
    upcoming_tasks = (
        Activity.query
        .filter(
            Activity.type == "task",
            Activity.completed == False,
            Activity.due_date >= today
        )
        .order_by(Activity.due_date)
        .limit(5).all()
    )

    # Contact status breakdown
    status_counts = {
        s: Contact.query.filter_by(status=s).count()
        for s in ["lead", "prospect", "customer", "churned"]
    }

    return render_template(
        "crm/dashboard.html",
        total_contacts=total_contacts,
        total_companies=total_companies,
        total_deals=total_deals,
        open_deals=open_deals,
        won_value=won_value,
        pipeline_data=pipeline_data,
        recent_activities=recent_activities,
        monthly_won=monthly_won,
        upcoming_tasks=upcoming_tasks,
        status_counts=status_counts,
        pipeline_stages=PIPELINE_STAGES,
    )


# ─────────────────────────── AUTH ───────────────────────────

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = CRMUser.query.filter_by(email=email).first()
        if user and user.check_password(password) and user.is_active_user:
            login_user(user)
            flash(f"Welcome back, {user.name}! 👋", "success")
            return redirect(request.args.get("next") or url_for("dashboard"))
        flash("Invalid email or password.", "error")
    return render_template("crm/login.html")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been signed out.", "info")
    return redirect(url_for("login"))


# ─────────────────────────── CONTACTS ───────────────────────────

@app.route("/contacts")
@login_required
def contacts():
    q      = request.args.get("q", "").strip()
    status = request.args.get("status", "")
    source = request.args.get("source", "")
    page   = request.args.get("page", 1, type=int)

    query = Contact.query
    if q:
        like = f"%{q}%"
        query = query.filter(
            db.or_(
                Contact.first_name.ilike(like),
                Contact.last_name.ilike(like),
                Contact.email.ilike(like),
                Contact.phone.ilike(like),
            )
        )
    if status:
        query = query.filter_by(status=status)
    if source:
        query = query.filter_by(source=source)

    contacts_page = query.order_by(Contact.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    all_tags = Tag.query.order_by(Tag.name).all()
    all_users = CRMUser.query.filter_by(is_active_user=True).all()
    return render_template(
        "crm/contacts.html",
        contacts=contacts_page,
        q=q,
        status=status,
        source=source,
        all_tags=all_tags,
        all_users=all_users,
    )


@app.route("/contacts/new", methods=["GET", "POST"])
@login_required
def new_contact():
    if request.method == "POST":
        first_name = request.form.get("first_name", "").strip()
        last_name  = request.form.get("last_name", "").strip()
        email      = request.form.get("email", "").strip()
        phone      = request.form.get("phone", "").strip()
        job_title  = request.form.get("job_title", "").strip()
        company_id = request.form.get("company_id", type=int)
        status     = request.form.get("status", "lead")
        source     = request.form.get("source", "")
        notes      = request.form.get("notes", "").strip()
        owner_id   = request.form.get("owner_id", type=int) or current_user.id
        tag_ids    = request.form.getlist("tag_ids", type=int)

        if not first_name or not last_name:
            flash("First and last name are required.", "error")
        else:
            contact = Contact(
                first_name=first_name, last_name=last_name, email=email,
                phone=phone, job_title=job_title, company_id=company_id or None,
                status=status, source=source, notes=notes, owner_id=owner_id
            )
            if tag_ids:
                contact.tags = Tag.query.filter(Tag.id.in_(tag_ids)).all()
            db.session.add(contact)
            db.session.commit()
            flash(f"Contact '{contact.full_name}' created.", "success")
            return redirect(url_for("contact_detail", contact_id=contact.id))
    companies = Company.query.order_by(Company.name).all()
    all_tags  = Tag.query.order_by(Tag.name).all()
    all_users = CRMUser.query.filter_by(is_active_user=True).all()
    return render_template("crm/contact_form.html",
                           companies=companies, all_tags=all_tags,
                           all_users=all_users, is_edit=False)


@app.route("/contacts/<int:contact_id>")
@login_required
def contact_detail(contact_id):
    contact = Contact.query.get_or_404(contact_id)
    activities = (
        Activity.query.filter_by(contact_id=contact.id)
        .order_by(Activity.created_at.desc()).all()
    )
    deals = contact.deals.order_by(Deal.created_at.desc()).all()
    all_users = CRMUser.query.filter_by(is_active_user=True).all()
    return render_template(
        "crm/contact_detail.html",
        contact=contact, activities=activities, deals=deals,
        pipeline_stages=PIPELINE_STAGES, all_users=all_users,
    )


@app.route("/contacts/<int:contact_id>/edit", methods=["GET", "POST"])
@login_required
def edit_contact(contact_id):
    contact = Contact.query.get_or_404(contact_id)
    if request.method == "POST":
        contact.first_name = request.form.get("first_name", "").strip()
        contact.last_name  = request.form.get("last_name",  "").strip()
        contact.email      = request.form.get("email",      "").strip()
        contact.phone      = request.form.get("phone",      "").strip()
        contact.job_title  = request.form.get("job_title",  "").strip()
        company_id         = request.form.get("company_id", type=int)
        contact.company_id = company_id or None
        contact.status     = request.form.get("status", "lead")
        contact.source     = request.form.get("source", "")
        contact.notes      = request.form.get("notes", "").strip()
        contact.owner_id   = request.form.get("owner_id", type=int) or current_user.id
        tag_ids            = request.form.getlist("tag_ids", type=int)
        contact.tags       = Tag.query.filter(Tag.id.in_(tag_ids)).all() if tag_ids else []

        if not contact.first_name or not contact.last_name:
            flash("First and last name are required.", "error")
        else:
            db.session.commit()
            flash("Contact updated.", "success")
            return redirect(url_for("contact_detail", contact_id=contact.id))

    companies = Company.query.order_by(Company.name).all()
    all_tags  = Tag.query.order_by(Tag.name).all()
    all_users = CRMUser.query.filter_by(is_active_user=True).all()
    return render_template("crm/contact_form.html", contact=contact,
                           companies=companies, all_tags=all_tags,
                           all_users=all_users, is_edit=True)


@app.route("/contacts/<int:contact_id>/delete", methods=["POST"])
@login_required
def delete_contact(contact_id):
    contact = Contact.query.get_or_404(contact_id)
    name = contact.full_name
    db.session.delete(contact)
    db.session.commit()
    flash(f"Contact '{name}' deleted.", "info")
    return redirect(url_for("contacts"))


# ─────────────────────────── COMPANIES ───────────────────────────

@app.route("/companies")
@login_required
def companies():
    q    = request.args.get("q", "").strip()
    page = request.args.get("page", 1, type=int)
    query = Company.query
    if q:
        like = f"%{q}%"
        query = query.filter(
            db.or_(
                Company.name.ilike(like),
                Company.website.ilike(like),
                Company.industry.ilike(like),
            )
        )
    companies_page = query.order_by(Company.name).paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template("crm/companies.html", companies=companies_page, q=q)


@app.route("/companies/new", methods=["GET", "POST"])
@login_required
def new_company():
    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        website  = request.form.get("website", "").strip()
        industry = request.form.get("industry", "").strip()
        phone    = request.form.get("phone", "").strip()
        address  = request.form.get("address", "").strip()
        notes    = request.form.get("notes", "").strip()
        emp      = request.form.get("employee_count", type=int)

        if not name:
            flash("Company name is required.", "error")
        else:
            company = Company(name=name, website=website, industry=industry,
                              phone=phone, address=address, notes=notes,
                              employee_count=emp)
            db.session.add(company)
            db.session.commit()
            flash(f"Company '{name}' created.", "success")
            return redirect(url_for("company_detail", company_id=company.id))
    all_tags = Tag.query.order_by(Tag.name).all()
    return render_template("crm/company_form.html", all_tags=all_tags, is_edit=False)


@app.route("/companies/<int:company_id>")
@login_required
def company_detail(company_id):
    company  = Company.query.get_or_404(company_id)
    contacts = company.contacts.order_by(Contact.first_name).all()
    deals    = company.deals.order_by(Deal.created_at.desc()).all()
    return render_template("crm/company_detail.html",
                           company=company, contacts=contacts, deals=deals,
                           pipeline_stages=PIPELINE_STAGES)


@app.route("/companies/<int:company_id>/edit", methods=["GET", "POST"])
@login_required
def edit_company(company_id):
    company = Company.query.get_or_404(company_id)
    if request.method == "POST":
        company.name           = request.form.get("name", "").strip()
        company.website        = request.form.get("website", "").strip()
        company.industry       = request.form.get("industry", "").strip()
        company.phone          = request.form.get("phone", "").strip()
        company.address        = request.form.get("address", "").strip()
        company.notes          = request.form.get("notes", "").strip()
        company.employee_count = request.form.get("employee_count", type=int)
        tag_ids = request.form.getlist("tag_ids", type=int)
        company.tags = Tag.query.filter(Tag.id.in_(tag_ids)).all() if tag_ids else []

        if not company.name:
            flash("Company name is required.", "error")
        else:
            db.session.commit()
            flash("Company updated.", "success")
            return redirect(url_for("company_detail", company_id=company.id))
    all_tags = Tag.query.order_by(Tag.name).all()
    return render_template("crm/company_form.html", company=company,
                           all_tags=all_tags, is_edit=True)


@app.route("/companies/<int:company_id>/delete", methods=["POST"])
@login_required
def delete_company(company_id):
    company = Company.query.get_or_404(company_id)
    name = company.name
    db.session.delete(company)
    db.session.commit()
    flash(f"Company '{name}' deleted.", "info")
    return redirect(url_for("companies"))


# ─────────────────────────── DEALS / PIPELINE ───────────────────────────

@app.route("/deals")
@login_required
def deals():
    q      = request.args.get("q", "").strip()
    stage  = request.args.get("stage", "")
    view   = request.args.get("view", "list")   # list | kanban
    page   = request.args.get("page", 1, type=int)

    query = Deal.query
    if q:
        query = query.filter(Deal.title.ilike(f"%{q}%"))
    if stage:
        query = query.filter_by(stage=stage)

    if view == "kanban":
        all_deals = query.order_by(Deal.created_at.desc()).all()
        kanban = {s: [] for s in PIPELINE_STAGES}
        for d in all_deals:
            if d.stage in kanban:
                kanban[d.stage].append(d)
        return render_template("crm/deals_kanban.html",
                               kanban=kanban, pipeline_stages=PIPELINE_STAGES,
                               q=q, view=view)

    deals_page = query.order_by(Deal.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template("crm/deals.html",
                           deals=deals_page, q=q, stage=stage,
                           pipeline_stages=PIPELINE_STAGES, view=view)


@app.route("/deals/new", methods=["GET", "POST"])
@login_required
def new_deal():
    if request.method == "POST":
        title       = request.form.get("title", "").strip()
        value       = request.form.get("value", 0, type=float)
        currency    = request.form.get("currency", "USD")
        stage       = request.form.get("stage", "New")
        probability = request.form.get("probability", 20, type=int)
        contact_id  = request.form.get("contact_id", type=int)
        company_id  = request.form.get("company_id", type=int)
        close_date  = request.form.get("close_date", "")
        description = request.form.get("description", "").strip()
        owner_id    = request.form.get("owner_id", type=int) or current_user.id

        if not title:
            flash("Deal title is required.", "error")
        else:
            deal = Deal(
                title=title, value=value, currency=currency,
                stage=stage, probability=probability,
                contact_id=contact_id or None,
                company_id=company_id or None,
                close_date=date.fromisoformat(close_date) if close_date else None,
                description=description,
                owner_id=owner_id
            )
            db.session.add(deal)
            db.session.commit()
            flash(f"Deal '{title}' created.", "success")
            return redirect(url_for("deal_detail", deal_id=deal.id))

    contacts  = Contact.query.order_by(Contact.first_name).all()
    companies = Company.query.order_by(Company.name).all()
    all_users = CRMUser.query.filter_by(is_active_user=True).all()
    return render_template("crm/deal_form.html",
                           contacts=contacts, companies=companies,
                           pipeline_stages=PIPELINE_STAGES,
                           all_users=all_users, is_edit=False)


@app.route("/deals/<int:deal_id>")
@login_required
def deal_detail(deal_id):
    deal = Deal.query.get_or_404(deal_id)
    activities = (
        Activity.query.filter_by(deal_id=deal.id)
        .order_by(Activity.created_at.desc()).all()
    )
    all_users = CRMUser.query.filter_by(is_active_user=True).all()
    return render_template("crm/deal_detail.html",
                           deal=deal, activities=activities,
                           pipeline_stages=PIPELINE_STAGES,
                           all_users=all_users)


@app.route("/deals/<int:deal_id>/edit", methods=["GET", "POST"])
@login_required
def edit_deal(deal_id):
    deal = Deal.query.get_or_404(deal_id)
    if request.method == "POST":
        deal.title       = request.form.get("title", "").strip()
        deal.value       = request.form.get("value", 0, type=float)
        deal.currency    = request.form.get("currency", "USD")
        deal.stage       = request.form.get("stage", "New")
        deal.probability = request.form.get("probability", 20, type=int)
        contact_id       = request.form.get("contact_id", type=int)
        company_id       = request.form.get("company_id", type=int)
        close_date       = request.form.get("close_date", "")
        deal.description = request.form.get("description", "").strip()
        deal.owner_id    = request.form.get("owner_id", type=int) or current_user.id
        deal.contact_id  = contact_id or None
        deal.company_id  = company_id or None
        deal.close_date  = date.fromisoformat(close_date) if close_date else None

        if not deal.title:
            flash("Deal title is required.", "error")
        else:
            db.session.commit()
            flash("Deal updated.", "success")
            return redirect(url_for("deal_detail", deal_id=deal.id))

    contacts  = Contact.query.order_by(Contact.first_name).all()
    companies = Company.query.order_by(Company.name).all()
    all_users = CRMUser.query.filter_by(is_active_user=True).all()
    return render_template("crm/deal_form.html", deal=deal,
                           contacts=contacts, companies=companies,
                           pipeline_stages=PIPELINE_STAGES,
                           all_users=all_users, is_edit=True)


@app.route("/deals/<int:deal_id>/stage", methods=["POST"])
@login_required
def update_deal_stage(deal_id):
    """AJAX endpoint – move deal to new stage from Kanban."""
    deal = Deal.query.get_or_404(deal_id)
    new_stage = request.json.get("stage", "")
    if new_stage not in PIPELINE_STAGES:
        return jsonify({"error": "Invalid stage"}), 400
    deal.stage = new_stage
    db.session.commit()
    return jsonify({"status": "ok", "stage": deal.stage})


@app.route("/deals/<int:deal_id>/delete", methods=["POST"])
@login_required
def delete_deal(deal_id):
    deal = Deal.query.get_or_404(deal_id)
    title = deal.title
    db.session.delete(deal)
    db.session.commit()
    flash(f"Deal '{title}' deleted.", "info")
    return redirect(url_for("deals"))


# ─────────────────────────── ACTIVITIES ───────────────────────────

@app.route("/activities")
@login_required
def activities():
    type_filter = request.args.get("type", "")
    done_filter = request.args.get("done", "")
    page = request.args.get("page", 1, type=int)

    query = Activity.query
    if type_filter:
        query = query.filter_by(type=type_filter)
    if done_filter == "pending":
        query = query.filter_by(completed=False)
    elif done_filter == "done":
        query = query.filter_by(completed=True)

    acts_page = query.order_by(Activity.created_at.desc()).paginate(
        page=page, per_page=25, error_out=False
    )
    return render_template("crm/activities.html",
                           activities=acts_page,
                           type_filter=type_filter,
                           done_filter=done_filter)


@app.route("/activities/new", methods=["GET", "POST"])
@login_required
def new_activity():
    contact_id = request.args.get("contact_id", type=int)
    deal_id    = request.args.get("deal_id", type=int)

    if request.method == "POST":
        atype      = request.form.get("type", "note")
        subject    = request.form.get("subject", "").strip()
        body       = request.form.get("body", "").strip()
        due_date_s = request.form.get("due_date", "")
        contact_id = request.form.get("contact_id", type=int)
        deal_id    = request.form.get("deal_id", type=int)

        if not subject:
            flash("Subject is required.", "error")
        else:
            due_date = datetime.fromisoformat(due_date_s) if due_date_s else None
            activity = Activity(
                type=atype, subject=subject, body=body,
                due_date=due_date, contact_id=contact_id or None,
                deal_id=deal_id or None, created_by=current_user.id
            )
            db.session.add(activity)
            db.session.commit()
            flash("Activity logged.", "success")
            if contact_id:
                return redirect(url_for("contact_detail", contact_id=contact_id))
            if deal_id:
                return redirect(url_for("deal_detail", deal_id=deal_id))
            return redirect(url_for("activities"))

    contacts = Contact.query.order_by(Contact.first_name).all()
    deals    = Deal.query.order_by(Deal.title).all()
    return render_template("crm/activity_form.html",
                           contacts=contacts, deals=deals,
                           preselect_contact=contact_id,
                           preselect_deal=deal_id)


@app.route("/activities/<int:act_id>/complete", methods=["POST"])
@login_required
def complete_activity(act_id):
    act = Activity.query.get_or_404(act_id)
    act.completed = True
    db.session.commit()
    flash("Activity marked as complete.", "success")
    return redirect(request.referrer or url_for("activities"))


@app.route("/activities/<int:act_id>/delete", methods=["POST"])
@login_required
def delete_activity(act_id):
    act = Activity.query.get_or_404(act_id)
    db.session.delete(act)
    db.session.commit()
    flash("Activity deleted.", "info")
    return redirect(request.referrer or url_for("activities"))


# ─────────────────────────── TAGS ───────────────────────────

@app.route("/tags")
@login_required
def tags():
    all_tags = Tag.query.order_by(Tag.name).all()
    return render_template("crm/tags.html", tags=all_tags)


@app.route("/tags/new", methods=["POST"])
@login_required
def new_tag():
    name  = request.form.get("name", "").strip()
    color = request.form.get("color", "#6366f1")
    if not name:
        flash("Tag name required.", "error")
    elif Tag.query.filter_by(name=name).first():
        flash("That tag already exists.", "info")
    else:
        db.session.add(Tag(name=name, color=color))
        db.session.commit()
        flash(f"Tag '{name}' created.", "success")
    return redirect(url_for("tags"))


@app.route("/tags/<int:tag_id>/delete", methods=["POST"])
@login_required
def delete_tag(tag_id):
    tag = Tag.query.get_or_404(tag_id)
    db.session.delete(tag)
    db.session.commit()
    flash("Tag deleted.", "info")
    return redirect(url_for("tags"))


# ─────────────────────────── USERS (ADMIN) ───────────────────────────

@app.route("/users")
@role_required("admin")
def users():
    all_users = CRMUser.query.order_by(CRMUser.name).all()
    return render_template("crm/users.html", users=all_users)


@app.route("/users/new", methods=["GET", "POST"])
@role_required("admin")
def new_user():
    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role     = request.form.get("role", "sales_rep")

        if not name or not email or len(password) < 6:
            flash("Name, email, and a 6+ character password are required.", "error")
        elif CRMUser.query.filter_by(email=email).first():
            flash("Email already in use.", "error")
        else:
            u = CRMUser(name=name, email=email, role=role)
            u.set_password(password)
            db.session.add(u)
            db.session.commit()
            flash(f"User '{name}' created.", "success")
            return redirect(url_for("users"))
    return render_template("crm/user_form.html", is_edit=False)


@app.route("/users/<int:user_id>/toggle", methods=["POST"])
@role_required("admin")
def toggle_user(user_id):
    u = CRMUser.query.get_or_404(user_id)
    if u.id == current_user.id:
        flash("You cannot deactivate your own account.", "error")
    else:
        u.is_active_user = not u.is_active_user
        db.session.commit()
        flash(f"User {'activated' if u.is_active_user else 'deactivated'}.", "info")
    return redirect(url_for("users"))


# ─────────────────────────── API (JSON) ───────────────────────────

@app.route("/api/pipeline-summary")
@login_required
def api_pipeline_summary():
    data = []
    for stage in PIPELINE_STAGES:
        count = Deal.query.filter_by(stage=stage).count()
        value = db.session.query(
            db.func.coalesce(db.func.sum(Deal.value), 0)
        ).filter_by(stage=stage).scalar() or 0
        data.append({"stage": stage, "count": count, "value": float(value)})
    return jsonify(data)


@app.route("/api/contacts/search")
@login_required
def api_contacts_search():
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify([])
    like = f"%{q}%"
    results = Contact.query.filter(
        db.or_(
            Contact.first_name.ilike(like),
            Contact.last_name.ilike(like),
            Contact.email.ilike(like),
        )
    ).limit(10).all()
    return jsonify([
        {"id": c.id, "name": c.full_name, "email": c.email or ""}
        for c in results
    ])


# ─────────────────────────── ERROR PAGES ───────────────────────────

@app.errorhandler(403)
def forbidden(e):
    return render_template("crm/error.html", code=403,
                           message="You don't have permission to access this page."), 403

@app.errorhandler(404)
def not_found(e):
    return render_template("crm/error.html", code=404,
                           message="Page not found."), 404


# ─────────────────────────── DB INIT & RUN ───────────────────────────

def create_tables():
    with app.app_context():
        db.create_all()


if __name__ == "__main__":
    create_tables()
    app.run(debug=True, port=5001)
