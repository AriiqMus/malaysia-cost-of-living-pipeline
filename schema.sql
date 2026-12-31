CREATE TABLE fuel_price (
    series_type      TEXT          NOT NULL,
    date             DATE          NOT NULL,
    ron95            NUMERIC(6,2)  NOT NULL,
    ron97            NUMERIC(6,2)  NOT NULL,
    diesel           NUMERIC(6,2)  NOT NULL,
    diesel_eastmsia  NUMERIC(6,2)  NOT NULL,

    ron95_budi95     NUMERIC(6,2),
    ron95_skps       NUMERIC(6,2),
    diesel_skds      NUMERIC(6,2),
    diesel_budi      NUMERIC(6,2),

    PRIMARY KEY (series_type, date)
);