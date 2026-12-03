"""
Seed the CRM database with realistic demo data.
Run:  python crm_seed.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from crm_app import app, db, CRMUser, Company, Contact, Deal, Activity, Tag, PIPELINE_STAGES
from datetime import datetime, date, timedelta
import random

INDUSTRIES = ["Technology", "Finance", "Healthcare", "Retail", "Manufacturing",
              "Education", "Real Estate", "Consulting", "Media", "Energy"]

SOURCES = ["website", "referral", "cold_outreach", "event", "social", "other"]
STATUSES = ["lead", "prospect", "customer", "churned"]
ACT_TYPES = ["note", "call", "email", "meeting", "task"]

COMPANIES_DATA = [
    ("Acme Corp", "acmecorp.com", "Technology", 500),
    ("Globex Industries", "globex.com", "Manufacturing", 1200),
    ("Initech Solutions", "initech.io", "Consulting", 80),
    ("Umbrella Systems", "umbrella.tech", "Healthcare", 3000),
    ("Dunder Mifflin", "dundermifflin.com", "Retail", 150),
    ("Pied Piper", "piedpiper.com", "Technology", 25),
    ("Hooli", "hooli.com", "Technology", 10000),
    ("Waystar Royco", "waystar.com", "Media", 5000),
    ("Prestige Worldwide", "prestigeww.com", "Finance", 200),
    ("Sterling Cooper", "sterlingcooper.com", "Media", 350),
]

CONTACTS_DATA = [
    ("John", "Smith",   "john.smith@acmecorp.com",     "+1-555-0101", "CTO"),
    ("Sarah", "Connor", "sarah.connor@globex.com",     "+1-555-0102", "VP Sales"),
    ("Michael", "Scott","m.scott@dundermifflin.com",   "+1-555-0103", "Regional Manager"),
    ("Dwight", "Schrute","d.schrute@dundermifflin.com","+1-555-0104", "Sales Representative"),
    ("Elon", "Musk",    "elon@piedpiper.com",          "+1-555-0105", "CEO"),
    ("Pam", "Beesly",   "p.beesly@dundermifflin.com",  "+1-555-0106", "Office Administrator"),
    ("Jim", "Halpert",  "j.halpert@dundermifflin.com", "+1-555-0107", "Sales Manager"),
    ("Angela", "Martin","a.martin@initech.io",         "+1-555-0108", "Controller"),
    ("Kevin", "Malone", "k.malone@initech.io",         "+1-555-0109", "Accountant"),
    ("Oscar", "Martinez","o.martinez@hooli.com",        "+1-555-0110", "Data Analyst"),
    ("Leslie", "Knope", "l.knope@umbrella.tech",       "+1-555-0111", "Director"),
    ("Ron", "Swanson",  "r.swanson@umbrella.tech",     "+1-555-0112", "Deputy Director"),
    ("April", "Ludgate","a.ludgate@prestige.com",      "+1-555-0113", "Assistant"),
    ("Ben", "Wyatt",    "b.wyatt@prestige.com",        "+1-555-0114", "CFO"),
    ("Chris", "Traeger","c.traeger@waystar.com",        "+1-555-0115", "City Manager"),
]

DEAL_TITLES = [
    "Annual Software License", "Enterprise Support Contract",
    "Platform Upgrade Project", "Cloud Migration Deal",
    "Managed Services Agreement", "Professional Services Bundle",
    "API Integration License", "Training & Onboarding Package",
    "Custom Development Contract", "SaaS Subscription – Pro",
    "Hardware + Software Bundle", "Consulting Retainer",
    "Data Analytics Platform", "Security Audit & Compliance",
    "Marketing Automation Suite",
]

ACTIVITY_SUBJECTS = [
    "Initial discovery call", "Follow-up email sent",
    "Demo scheduled", "Proposal sent", "Contract review meeting",
    "Intro call with decision maker", "Send case study",
    "Check in on RFP", "Negotiate pricing", "Onboarding call",
    "Quarterly business review", "Support ticket resolved",
    "Renewal discussion", "Upsell opportunity identified", "Cold email sequence",
]


def seed():
    with app.app_context():
        db.drop_all()
        db.create_all()
        print("🗄  Tables created.")

        # --- Tags ---
        tags = []
        tag_data = [
            ("VIP",        "#ef4444"),
            ("Hot Lead",   "#f59e0b"),
            ("Enterprise", "#6366f1"),
            ("SMB",        "#10b981"),
            ("Partner",    "#ec4899"),
            ("Cold",       "#6b7280"),
        ]
        for name, color in tag_data:
            t = Tag(name=name, color=color)
            db.session.add(t)
            tags.append(t)
        db.session.flush()
        print(f"🏷  {len(tags)} tags created.")

        # --- Users ---
        admin = CRMUser(name="Admin User", email="admin@crm.com", role="admin")
        admin.set_password("admin123")

        manager = CRMUser(name="Alice Johnson", email="alice@crm.com", role="sales_manager")
        manager.set_password("pass1234")

        rep1 = CRMUser(name="Bob Williams", email="bob@crm.com", role="sales_rep")
        rep1.set_password("pass1234")

        rep2 = CRMUser(name="Carol Davis", email="carol@crm.com", role="sales_rep")
        rep2.set_password("pass1234")

        users = [admin, manager, rep1, rep2]
        for u in users:
            db.session.add(u)
        db.session.flush()
        print(f"👤  {len(users)} users created.")

        # --- Companies ---
        companies = []
        for name, website, industry, emp in COMPANIES_DATA:
            c = Company(
                name=name, website=website, industry=industry,
                employee_count=emp,
                phone=f"+1-555-{random.randint(1000,9999)}",
                address=f"{random.randint(1,999)} Main St, City, USA",
                notes=f"Key account in {industry}.",
            )
            c.tags = random.sample(tags, k=random.randint(0, 2))
            db.session.add(c)
            companies.append(c)
        db.session.flush()
        print(f"🏢  {len(companies)} companies created.")

        # --- Contacts ---
        contacts = []
        all_users_local = [admin, manager, rep1, rep2]
        for i, (fn, ln, email, phone, title) in enumerate(CONTACTS_DATA):
            company = companies[i % len(companies)]
            status  = random.choice(STATUSES)
            owner   = random.choice(all_users_local)
            c = Contact(
                first_name=fn, last_name=ln, email=email, phone=phone,
                job_title=title, company_id=company.id,
                status=status, source=random.choice(SOURCES),
                notes=f"Met at industry event. Interested in {company.industry} solutions.",
                owner_id=owner.id
            )
            c.tags = random.sample(tags, k=random.randint(0, 2))
            db.session.add(c)
            contacts.append(c)
        db.session.flush()
        print(f"👥  {len(contacts)} contacts created.")

        # --- Deals ---
        deals = []
        for i, title in enumerate(DEAL_TITLES):
            contact = contacts[i % len(contacts)]
            company = contact.company
            stage   = random.choice(PIPELINE_STAGES)
            owner   = random.choice(all_users_local)
            value   = round(random.uniform(5_000, 150_000), 2)
            prob_map = {
                "New": 20, "Qualified": 40, "Proposal": 60,
                "Negotiation": 75, "Closed Won": 100, "Closed Lost": 0
            }
            d = Deal(
                title=title, value=value, currency="USD",
                stage=stage, probability=prob_map[stage],
                contact_id=contact.id, company_id=company.id if company else None,
                owner_id=owner.id,
                close_date=date.today() + timedelta(days=random.randint(7, 90)),
                description=f"Strategic deal for {company.name if company else 'client'}.",
            )
            db.session.add(d)
            deals.append(d)
        db.session.flush()
        print(f"💰  {len(deals)} deals created.")

        # --- Activities ---
        activity_count = 0
        for i, subject in enumerate(ACTIVITY_SUBJECTS):
            contact = contacts[i % len(contacts)]
            deal    = deals[i % len(deals)] if i < len(deals) else None
            atype   = random.choice(ACT_TYPES)
            days_ago = random.randint(0, 60)
            created = datetime.utcnow() - timedelta(days=days_ago)
            due = datetime.utcnow() + timedelta(days=random.randint(1, 30)) if atype == "task" else None
            a = Activity(
                type=atype, subject=subject,
                body=f"Details about '{subject}' with {contact.full_name}.",
                due_date=due,
                completed=(days_ago > 30),
                contact_id=contact.id,
                deal_id=deal.id if deal else None,
                created_by=random.choice(all_users_local).id,
                created_at=created
            )
            db.session.add(a)
            activity_count += 1
        db.session.commit()
        print(f"📋  {activity_count} activities created.")

        print("\n✅  CRM database seeded successfully!")
        print("\n🔑  Login credentials:")
        print("   admin@crm.com        / admin123   (admin)")
        print("   alice@crm.com        / pass1234   (sales_manager)")
        print("   bob@crm.com          / pass1234   (sales_rep)")
        print("   carol@crm.com        / pass1234   (sales_rep)")


if __name__ == "__main__":
    seed()
