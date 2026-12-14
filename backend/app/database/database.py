from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.settings.config import settings

engine = create_engine(settings.database_url)
sessionlocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)
Base = declarative_base()

#dependency
def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()