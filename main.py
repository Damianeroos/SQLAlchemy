from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, select, delete, ForeignKey, Table
from sqlalchemy.orm import declarative_base, Session, relationship
import random

Base = declarative_base()

enrollments = Table(
    "enrollments",
    Base.metadata,
    Column("experiment_id", Integer, ForeignKey("Experiment.id"), primary_key=True),
    Column("subject_id", Integer, ForeignKey("Subject.id"), primary_key=True)
)

class Experiment(Base):
    __tablename__='Experiment'
    id = Column(Integer, primary_key=True)
    title = Column(String(50), nullable=False)
    created_at = Column(Integer, nullable=False)
    finished = Column(Boolean, default=False)
    datapoint = relationship("DataPoint", back_populates="experiment")
    subject = relationship("Subject", secondary=enrollments, back_populates="experiment")

class DataPoint(Base):
    __tablename__='DataPoint'
    id = Column(Integer, primary_key=True)
    real_value = Column(Float, nullable=False)
    target_value = Column(Float, nullable=False)
    experiment_id = Column(Integer, ForeignKey("Experiment.id"))
    experiment = relationship("Experiment", back_populates="datapoint")

class Subject(Base):
    __tablename__='Subject'
    id = Column(Integer, primary_key=True)
    gdpr_accepted = Column(Boolean, default=False)
    experiment = relationship("Experiment", secondary=enrollments, back_populates="subject")

def main():
    engine = create_engine("sqlite:///test.db", echo=True)
    print(f"\033[32mCreated engine: {engine.connect()}\033[0m")
    Base.metadata.create_all(engine)
    print(f"\033[32mCreated tables\033[0m")

    with Session(engine) as session:
        #adding rows
        session.add_all([
            Experiment(title="exp1", created_at=1),
            Experiment(title="exp2", created_at=1)
        ])
        session.commit()
        print(f"\033[32mAdded 2 records into Experiment table. Row count: {session.query(Experiment).count()}\033[0m")

        for i in range(10):
            session.add(DataPoint(real_value=random.random(), target_value=random.random(), experiment_id=i%2+1))
        session.commit()
        print(f"\033[32mAdded 10 records into DataPoint table. Row count: {session.query(DataPoint).count()}\033[0m")

        #downloading rows
        experiments = session.scalars(select(Experiment)).all()
        print(f"\033[32mTable Experiment:\033[0m")
        for exp in experiments:
            print(f"\033[33mid: {exp.id}, title: {exp.title}, created_at: {exp.created_at}, finished: {exp.finished}\033[0m")
        data_point = session.scalars(select(DataPoint)).all()
        print(f"\033[32mTable DataPoint:\033[0m")
        for point in data_point:
            print(f"\033[33mid: {point.id}, real_value: {point.real_value}, target_value: {point.target_value}, experiment_id: {point.experiment_id}\033[0m")

        #updating Experiment rows
        for exp in experiments:
            exp.finished = True
        session.commit()
        experiments = session.scalars(select(Experiment)).all()
        print(f"\033[32mUpdating Table Experiment:\033[0m")
        for exp in experiments:
            print(f"\033[33mid: {exp.id}, title: {exp.title}, created_at: {exp.created_at}, \033[34mfinished: {exp.finished}\033[0m")

        #deleting all records
        print(f"\033[32mDeleting all rwos from tables\033[0m")
        session.execute(delete(Experiment))
        session.execute(delete(DataPoint))
        session.commit()
        print(f"\033[32mExperiment row count: {session.query(Experiment).count()}\033[0m")
        print(f"\033[32mDataPoint row count: {session.query(DataPoint).count()}\033[0m")



if __name__ == "__main__":
    print("start")
    main()