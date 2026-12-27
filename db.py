from sqlalchemy import create_engine, ForeignKey, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

class Base(DeclarativeBase):
    pass

class Subject(Base):
    __tablename__ = "subject"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    name: Mapped[str] = mapped_column(String(100))
    semester: Mapped[int]
    units: Mapped[list["Unit"]] = relationship(back_populates="subject")

class Unit(Base):
    __tablename__ = "unit"
    id: Mapped[str] = mapped_column(String(5), primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subject.id"))
    number: Mapped[int]
    subject: Mapped["Subject"] = relationship(back_populates="units")
    topics: Mapped[list["Topic"]] = relationship(back_populates="unit")

class Topic(Base):
    __tablename__ = "topic"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    unit_id: Mapped[str] = mapped_column(ForeignKey("unit.id"))
    unit: Mapped["Unit"] = relationship(back_populates="topics")

engine = create_engine("sqlite:///study.db")   # the database is just this file
Base.metadata.create_all(engine)               # CREATE TABLE

# INSERT
with Session(engine) as session:
    ds = Subject(id=203, name="OS", semester=3)
    ds.units.append(Unit(id="203_3", number=3))
    ds.units.append(Unit(id="203_4", number=4))
    session.add(ds)
    session.commit()                           # nothing is saved without this

# SELECT
with Session(engine) as session:
    for subject in session.scalars(select(Subject)):
        print(subject.name, [u.id for u in subject.units])