from flask import Blueprint, render_template

main = Blueprint("main", __name__)

# (route name, label, icon, stage that builds it)
PAGES = [
    ("dashboard", "Dashboard", "grid-1x2", 4),
    ("transactions", "Transactions", "arrow-left-right", 3),
    ("budgets", "Monthly Budget", "wallet2", 5),
    ("analytics", "Analytics", "bar-chart", 6),
    ("savings", "Savings Goals", "bullseye", 7),
    ("settings", "Settings", "gear", 8),
]


@main.app_context_processor
def navigation():
    return {"pages": PAGES}


def placeholder(name):
    page = next(p for p in PAGES if p[0] == name)
    return render_template(f"{name}.html", title=page[1], stage=page[3])


# Create one view function for each page
for name, label, icon, stage in PAGES:
    path = "/" if name == "dashboard" else f"/{name}"
    main.add_url_rule(path, name, lambda name=name: placeholder(name))
