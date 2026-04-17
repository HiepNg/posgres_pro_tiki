import pandas as pd
from sqlalchemy import create_engine
from config import load_config


def write_dataframe(df, table_name):
    config = load_config()

    engine = create_engine(
        f"postgresql+psycopg2://{config['user']}:{config['password']}"
        f"@{config['host']}:{config['port']}/{config['database']}"
    )

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",   
        index=False,
        chunksize=10000,
        method="multi"
    )

    engine.dispose()

    print(f"Đã ghi {len(df)} dòng vào bảng '{table_name}'")


if __name__ == "__main__":
    data_products = pd.read_csv("/home/hiphip/products.csv")

    print("Số dòng:", len(data_products))
    print("Cột:", data_products.columns.tolist())

    write_dataframe(data_products, "products")