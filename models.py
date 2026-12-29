from sqlalchemy import (create_engine, Column, Integer, String,
                        ForeignKey, Date)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

engine = create_engine("mysql+pymysql://root:elfene2007@localhost/unniversite")
Session = sessionmaker(bind=engine)
Base = declarative_base()

class Etudiant(Base):
    __tablename__ = "ETUDIANT"
    id = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    inscriptions = relationship("Inscription", back_populates="etudiant")

class Professeur(Base):
    __tablename__ = "PROFESSEUR"
    id = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    specialite = Column(String(100))
    enseignements = relationship("Enseignement", back_populates="professeur")

class Cours(Base):
    __tablename__ = "COURS"
    id = Column(Integer, primary_key=True)
    titre = Column(String(150), nullable=False)
    credits = Column(Integer)
    inscriptions = relationship("Inscription", back_populates="cours")
    enseignements = relationship("Enseignement", back_populates="cours")
    examens = relationship("Examen", back_populates="cours")

class Enseignement(Base):
    __tablename__ = "ENSEIGNEMENT"
    id = Column(Integer, primary_key=True)
    professeur_id = Column(Integer, ForeignKey("PROFESSEUR.id"))
    cours_id = Column(Integer, ForeignKey("COURS.id"))
    annee = Column(Integer)
    professeur = relationship("Professeur", back_populates="enseignements")
    cours = relationship("Cours", back_populates="enseignements")

class Inscription(Base):
    __tablename__ = "INSCRIPTION"
    id = Column(Integer, primary_key=True)
    etudiant_id = Column(Integer, ForeignKey("ETUDIANT.id"))
    cours_id = Column(Integer, ForeignKey("COURS.id"))
    date_inscription = Column(Date)
    etudiant = relationship("Etudiant", back_populates="inscriptions")
    cours = relationship("Cours", back_populates="inscriptions")

class Examen(Base):
    __tablename__ = "EXAMEN"
    id = Column(Integer, primary_key=True)
    cours_id = Column(Integer, ForeignKey("COURS.id"))
    date_examen = Column(Date)
    salle = Column(String(50))
    cours = relationship("Cours", back_populates="examens")