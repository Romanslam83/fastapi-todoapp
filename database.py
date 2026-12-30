# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy.ext.declarative import declarative_base

# SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:password@localhost/TodoapplicationDatabase'

# engine = create_engine(SQLALCHEMY_DATABASE_URL)

# SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

# Base =declarative_base()


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = 'postgresql://postgres.botqdhkurajotvgkgubl:roman01914081630@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres'
# SQLALCHEMY_DATABASE_URL = 'postgresql://postgres.botqdhkurajotvgkgubl:test321roman12@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

Base = declarative_base()