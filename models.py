from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

DATABASE_URL = "sqlite:///./quiz.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    icon = Column(String(50), default="📚")

    questions = relationship("Question", back_populates="topic")


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    difficulty = Column(Integer, default=2)  # 1=easy, 2=medium, 3=hard
    question_type = Column(String(20), default="multiple_choice")  # multiple_choice, type_answer
    question_text = Column(Text, nullable=False)
    code_snippet = Column(Text)  # Optional code to display
    option_a = Column(String(500))
    option_b = Column(String(500))
    option_c = Column(String(500))
    option_d = Column(String(500))
    correct_answer = Column(String(1), nullable=False)  # a, b, c, d
    explanation = Column(Text)

    # Spaced repetition fields
    times_shown = Column(Integer, default=0)
    times_correct = Column(Integer, default=0)
    last_shown = Column(DateTime)
    next_review = Column(DateTime)
    ease_factor = Column(Float, default=2.5)  # SM-2 algorithm
    interval = Column(Integer, default=1)  # days

    topic = relationship("Topic", back_populates="questions")
    attempts = relationship("Attempt", back_populates="question")


class Attempt(Base):
    __tablename__ = "attempts"

    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    user_answer = Column(String(1))
    is_correct = Column(Boolean, nullable=False)
    time_taken = Column(Integer)  # seconds
    created_at = Column(DateTime, default=datetime.utcnow)

    question = relationship("Question", back_populates="attempts")


class Session(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    mode = Column(String(50))  # mixed, topic, mistakes, timed
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=True)
    total_questions = Column(Integer, default=0)
    correct_answers = Column(Integer, default=0)
    started_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime)


class CodingProblem(Base):
    __tablename__ = "coding_problems"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String(100), nullable=False)  # Decorators, Context Managers, etc.
    difficulty = Column(Integer, default=2)  # 1=easy, 2=medium, 3=hard
    time_estimate = Column(Integer, default=15)  # minutes
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    starter_code = Column(Text)
    test_cases = Column(Text)
    solution = Column(Text, nullable=False)
    explanation = Column(Text)
    follow_up_questions = Column(Text)  # JSON array of strings

    # Progress tracking
    times_attempted = Column(Integer, default=0)
    times_solved = Column(Integer, default=0)
    last_attempted = Column(DateTime)
    is_bookmarked = Column(Boolean, default=False)


class CodingAttempt(Base):
    __tablename__ = "coding_attempts"

    id = Column(Integer, primary_key=True, index=True)
    problem_id = Column(Integer, ForeignKey("coding_problems.id"), nullable=False)
    user_code = Column(Text)
    is_solved = Column(Boolean, default=False)
    time_spent = Column(Integer)  # seconds
    created_at = Column(DateTime, default=datetime.utcnow)

    problem = relationship("CodingProblem")


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
