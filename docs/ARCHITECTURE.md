# SpendWise architecture

## Request flow
Browser -> routes.py (checks input with a form) -> calculations.py (money maths)
-> models.py (database) -> template -> browser. Chart.js receives data from the database as JSON.

Files to come: forms.py (Stage 3), money.py (Stage 2, exact number types).

## Money rules
- SQLite has no true decimal type, so amounts are stored as whole integers
  (scaled by 10,000) and read back in Python as Decimal.
- Exchange rate means KHR per 1 USD.
- Each money record saves: original amount, currency, rate, amount_usd, amount_khr.
  Changing the rate later never changes old records.
- Rounding is half-up.

## Schema (every table has id, created_at, updated_at)
"money" = amount, currency (USD/KHR), exchange_rate, amount_usd, amount_khr

| Table | Columns | Rules |
|---|---|---|
| categories | name, type (income/expense), icon, is_default | unique (name, type) |
| transactions | title, type, category_id FK, money, transaction_date, payment_method, notes | amount > 0; type matches category; index date, category, type |
| budgets | year, month, category_id FK (empty = overall), money | one per category per month; one overall per month; expense categories only |
| savings_goals | name, currency, target_amount, target_date (optional) | target > 0 |
| savings_contributions | goal_id FK, money, contribution_date, notes | amount > 0; deleted only with its goal |
| settings | display_currency, usd_to_khr_rate (starts at 4000) | single row |

Relationships: category 1-many transactions and budgets; goal 1-many contributions.
A category in use can't be deleted until its records are reassigned.

## Definitions
- Balance = income - expenses for the month.
- Monthly savings = goal contributions made that month.
- Goal progress = contributions converted to the goal's currency at their saved rates / target.
