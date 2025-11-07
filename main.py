from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Experiment(Base):
    __tablename__='Experiment'
    id = Column(Integer, primary_key=True)
    title = Column(String(50), nullable=False)
    created_at = Column(Integer, nullable=False)
    finished = Column(Boolean, default=False)
class DataPoint(Base):
    __tablename__='DataPoint'
    id = Column(Integer, primary_key=True)
    real_value = Column(Float, nullable=False)
    target_value = Column(Float, nullable=False)

def main():
    engine = create_engine("sqlite:///test.db", echo=True)
    print(f"\033[32mCreated engine: {engine.connect()}\033[0m")
    Base.metadata.create_all(engine)
    print(f"\033[32mCreated/Altered tables\033[0m")


if __name__ == "__main__":
    main()