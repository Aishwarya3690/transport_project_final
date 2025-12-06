from sqlalchemy import create_engine

def get_postgres_engine():
    engine = create_engine(
        "postgresql+psycopg2://postgres:Aishu%4011@localhost:5432/transport_project"
    )
    return engine
