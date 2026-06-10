

CREATE TABLE firms (
    firm_id SERIAL PRIMARY KEY,
    firm_name TEXT,
    website TEXT,
    hq TEXT,
    founded_year TEXT,
    aum TEXT,
    aum_clean NUMERIC,
    focus TEXT,
    latest_fund TEXT,
    latest_fund_size TEXT,
    notable_deal TEXT,
    source_url TEXT,
    source_type TEXT,
    qa_status TEXT
);

CREATE TABLE funds (
    fund_id SERIAL PRIMARY KEY,
    fund_name TEXT,
    firm_name TEXT,
    vintage_year TEXT,
    fund_size TEXT,
    currency TEXT,
    focus TEXT,
    geography TEXT
);

CREATE TABLE deals (
    deal_id SERIAL PRIMARY KEY,
    acquirer TEXT,
    target TEXT,
    deal_type TEXT,
    announcement_date TEXT,
    deal_value TEXT,
    currency TEXT,
    sector TEXT,
    country TEXT
);