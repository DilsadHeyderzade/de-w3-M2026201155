
CREATE TABLE dim_person (
    person_key INTEGER PRIMARY KEY,
    person_id INTEGER NOT NULL,
    name VARCHAR NOT NULL,
    branch VARCHAR NOT NULL,
    plan VARCHAR NOT NULL,
    valid_from DATE NOT NULL,
    valid_to DATE,
    is_current BOOLEAN NOT NULL,
    CHECK (valid_to IS NULL OR valid_to > valid_from)
);

CREATE TABLE dim_item (
    item_key INTEGER PRIMARY KEY,
    item_id INTEGER NOT NULL UNIQUE,
    title VARCHAR NOT NULL,
    category VARCHAR NOT NULL,
    price DECIMAL(10,2) NOT NULL CHECK (price >= 0)
);

CREATE TABLE dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    day INTEGER NOT NULL
);

CREATE TABLE fact_events (
    event_id INTEGER PRIMARY KEY,
    person_key INTEGER NOT NULL,
    item_key INTEGER NOT NULL,
    date_key INTEGER NOT NULL,
    branch VARCHAR NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    revenue DECIMAL(10,2) NOT NULL CHECK (revenue >= 0),
    FOREIGN KEY (person_key) REFERENCES dim_person(person_key),
    FOREIGN KEY (item_key) REFERENCES dim_item(item_key),
    FOREIGN KEY (date_key) REFERENCES dim_date(date_key)
);
