
from sqlalchemy import create_engine, text

engine = create_engine("duckdb:///week3.duckdb")

# SQL Injection üçün test input
user_input = "' OR '1'='1' -- "

with engine.connect() as conn:

    # 1. Təhlükəli üsul: SQL sorğusuna birbaşa mətn əlavə edilir
    vulnerable_query = f"""
        SELECT person_id, name, branch
        FROM raw_people
        WHERE branch = '{user_input}'
        LIMIT 10
    """

    print("VULNERABLE QUERY:")
    print(vulnerable_query)

    vulnerable_result = conn.execute(
        text(vulnerable_query)
    ).fetchall()

    print("\nSQL Injection nəticəsi:")
    print(vulnerable_result)

    # 2. Təhlükəsiz üsul: parametrli sorğu
    safe_query = text("""
        SELECT person_id, name, branch
        FROM raw_people
        WHERE branch = :branch
        LIMIT 10
    """)

    safe_result = conn.execute(
        safe_query,
        {"branch": user_input}
    ).fetchall()

    print("\nPARAMETERIZED QUERY nəticəsi:")
    print(safe_result)
