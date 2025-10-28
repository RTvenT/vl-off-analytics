from sqlalchemy import create_engine

import numpy as np 
import pandas as pd


DB_PATH = "../data/vl-off.db"
TABLES_NAMES = ["blackouts_buildings", "blackouts", 
                "buildings", "big_folk_districts",
                "streets", "districts", 
                "folk_districts", "cities"
                ]

engine = create_engine("sqlite:///" + DB_PATH)


def get_df(table_name: str) -> pd.DataFrame:
    querry = f'SELECT * FROM {table_name}'
    df = pd.read_sql(querry, engine, parse_dates=True)

    return df


def get_all_df() -> dict: 
    dataframes = {}

    for table_name in TABLES_NAMES:
        dataframes[table_name] = get_df(table_name)

    return dataframes


