
import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("duckdb:///week3.duckdb")

# CSV fayllarını oxuyuruq
people = pd.read_csv("onlayn_kurs_people_2026201155.csv")
items = pd.read_csv("onlayn_kurs_items_2026201155.csv")
events = pd.read_csv("onlayn_kurs_events_2026201155.csv")
changes = pd.read_csv("onlayn_kurs_changes_2026201155.csv")

events["event_date"] = pd.to_datetime(events["event_date"]).dt.date
changes["changed_at"] = pd.to_datetime(changes["changed_at"]).dt.date

# Tarix aralığı
start_date = min(events["event_date"])
end_date = max(events["event_date"])

# SCD Type 2 üçün dim_person hazırlayırıq
person_versions = []
person_key = 1

for person in people.itertuples(index=False):
    current = {
        "person_key": person_key,
        "person_id": person.person_id,
        "name": person.name,
        "branch": person.branch,
        "plan": person.plan,
        "valid_from": start_date,
        "valid_to": None,
        "is_current": True
    }

    person_key += 1

    person_changes = changes[
        changes["person_id"] == person.person_id
    ].sort_values("changed_at")

    for change in person_changes.itertuples(index=False):
        if change.changed_at <= current["valid_from"]:
            raise ValueError(
                f"Yanlış SCD2 tarixi: person_id={person.person_id}"
            )

        current["valid_to"] = change.changed_at
        current["is_current"] = False
        person_versions.append(current)

        current = {
            "person_key": person_key,
            "person_id": person.person_id,
            "name": person.name,
            "branch": change.new_branch,
            "plan": change.new_plan,
            "valid_from": change.changed_at,
            "valid_to": None,
            "is_current": True
        }
        person_key += 1

    person_versions.append(current)

dim_person = pd.DataFrame(person_versions)

# dim_item hazırlayırıq
dim_item = items.copy()
dim_item.insert(0, "item_key", range(1, len(dim_item) + 1))

# dim_date hazırlayırıq
dates = pd.date_range(start=start_date, end=end_date)

dim_date = pd.DataFrame({
    "date_key": [int(d.strftime("%Y%m%d")) for d in dates],
    "full_date": dates.date,
    "year": dates.year,
    "month": dates.month,
    "day": dates.day
})

# Açar uyğunluqları
item_keys = dict(zip(dim_item["item_id"], dim_item["item_key"]))

person_lookup = {}
for row in dim_person.itertuples(index=False):
    person_lookup.setdefault(row.person_id, []).append(row)

# Fact cədvəlini hazırlayırıq
fact_rows = []

for event in events.itertuples(index=False):
    matching_versions = [
        version for version in person_lookup[event.person_id]
        if version.valid_from <= event.event_date
        and (
            version.valid_to is None
            or event.event_date < version.valid_to
        )
    ]

    if not matching_versions:
        raise ValueError(
            f"Person version tapılmadı: event_id={event.event_id}"
        )

    version = matching_versions[-1]
    item = items.loc[items["item_id"] == event.item_id].iloc[0]

    fact_rows.append({
        "event_id": event.event_id,
        "person_key": version.person_key,
        "item_key": item_keys[event.item_id],
        "date_key": int(event.event_date.strftime("%Y%m%d")),
        "branch": event.branch,
        "quantity": event.quantity,
        "revenue": round(float(item["price"]) * event.quantity, 2)
    })

fact_events = pd.DataFrame(fact_rows)

# SQLAlchemy ilə verilənlər bazasına yükləmə
with engine.begin() as conn:

    # Əvvəlki cədvəlləri silirik (skript yenidən işlədiləndə)
    conn.execute(text("DROP TABLE IF EXISTS fact_events"))
    conn.execute(text("DROP TABLE IF EXISTS dim_date"))
    conn.execute(text("DROP TABLE IF EXISTS dim_item"))
    conn.execute(text("DROP TABLE IF EXISTS dim_person"))

    # schema.sql faylındakı cədvəlləri yaradırıq
    with open("schema.sql", "r", encoding="utf-8") as file:
        schema = file.read()

    for statement in schema.split(";"):
        if statement.strip():
            conn.execute(text(statement))

    # Ölçü cədvəlləri
    dim_person.to_sql("dim_person", conn, if_exists="append", index=False)
    dim_item.to_sql("dim_item", conn, if_exists="append", index=False)
    dim_date.to_sql("dim_date", conn, if_exists="append", index=False)

    # Fakt cədvəli
    fact_events.to_sql("fact_events", conn, if_exists="append", index=False)

    # Cədvəllərdəki sətir sayları
    for table in [
        "dim_person", "dim_item", "dim_date", "fact_events"
    ]:
        count = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()
        print(f"{table}: {count} rows")

print("Star Schema successfully loaded!")
