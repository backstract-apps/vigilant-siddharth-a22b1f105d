
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL


DATABASE_URL = URL.create(

    drivername='postgresql+psycopg2',

    username='sharmakeshav54126',
    password='GNjecx3dHJf4',
    host='ep-steep-fire-63657628-pooler.us-east-2.aws.neon.tech',
    port=5432,
    database='mayson-test'
)
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
