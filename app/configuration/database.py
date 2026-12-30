#prepare database URL
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = (
    "mssql+pyodbc://@%28localdb%29%5CMSSQLLocalDB/ai_application"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&trusted_connection=yes"
    "&TrustServerCertificate=yes"
               )


#The engine is responsible for managing communication between Python and SQL Server.This is part of sqlalchemy
#pool_pre_ping=True checks whether a pooled connection is alive before using it.
engine = create_engine(DATABASE_URL,pool_pre_ping=True)



#The engine manages database connectivity.But application also needs to perform DDL operations
#sessionmaker() creates a new session. parameters are for committing the code into github automatically.
SessionLocal = (sessionmaker
    (
    autocommit=False,
    autoflush=False,
    bind=engine
                ))

#responsible for setting up database connectivity and providing database sessions to the rest of your application.
Base=DeclarativeBase()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
