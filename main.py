from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_
from datetime import datetime, timedelta
from typing import Optional
import random

from models import init_db, get_db, Topic, Question, Attempt, Session as QuizSession, CodingProblem, CodingAttempt

app = FastAPI(title="Python Interview Quiz")

templates = Jinja2Templates(directory="templates")

init_db()


# ============ API Endpoints ============

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/topics")
def get_topics(db: Session = Depends(get_db)):
    topics = db.query(Topic).all()
    result = []
    for t in topics:
        total = db.query(Question).filter(Question.topic_id == t.id).count()
        mastered = db.query(Question).filter(
            Question.topic_id == t.id,
            Question.times_correct >= 3
        ).count()
        result.append({
            "id": t.id,
            "name": t.name,
            "description": t.description,
            "icon": t.icon,
            "total_questions": total,
            "mastered": mastered
        })
    return result


@app.get("/api/stats")
def get_stats(db: Session = Depends(get_db)):
    total_questions = db.query(Question).count()
    total_attempts = db.query(Attempt).count()
    correct_attempts = db.query(Attempt).filter(Attempt.is_correct == True).count()

    # Questions due for review (spaced repetition)
    now = datetime.utcnow()
    due_for_review = db.query(Question).filter(
        or_(
            Question.next_review <= now,
            Question.next_review == None
        )
    ).count()

    # Questions never seen
    never_seen = db.query(Question).filter(Question.times_shown == 0).count()

    # Weak questions (shown 3+ times, < 50% correct)
    weak_questions = db.query(Question).filter(
        Question.times_shown >= 3,
        (Question.times_correct * 1.0 / Question.times_shown) < 0.5
    ).count()

    # Topic-wise stats
    topic_stats = []
    topics = db.query(Topic).all()
    for t in topics:
        q_ids = [q.id for q in db.query(Question).filter(Question.topic_id == t.id).all()]
        if not q_ids:
            continue
        attempts = db.query(Attempt).filter(Attempt.question_id.in_(q_ids)).all()
        if attempts:
            correct = sum(1 for a in attempts if a.is_correct)
            topic_stats.append({
                "topic": t.name,
                "icon": t.icon,
                "attempts": len(attempts),
                "accuracy": round(correct / len(attempts) * 100, 1) if attempts else 0
            })

    return {
        "total_questions": total_questions,
        "total_attempts": total_attempts,
        "accuracy": round(correct_attempts / total_attempts * 100, 1) if total_attempts > 0 else 0,
        "due_for_review": due_for_review,
        "never_seen": never_seen,
        "weak_questions": weak_questions,
        "topic_stats": topic_stats
    }


@app.get("/api/dashboard")
def get_dashboard(db: Session = Depends(get_db)):
    """Comprehensive dashboard statistics"""
    now = datetime.utcnow()
    topics = db.query(Topic).all()

    # Overall stats
    total_questions = db.query(Question).count()
    total_attempts = db.query(Attempt).count()
    correct_attempts = db.query(Attempt).filter(Attempt.is_correct == True).count()
    questions_seen = db.query(Question).filter(Question.times_shown > 0).count()

    # Topic performance (for radar chart and rankings)
    topic_performance = []
    for t in topics:
        questions = db.query(Question).filter(Question.topic_id == t.id).all()
        if not questions:
            continue

        q_ids = [q.id for q in questions]
        attempts = db.query(Attempt).filter(Attempt.question_id.in_(q_ids)).all()
        correct = sum(1 for a in attempts if a.is_correct)
        accuracy = round(correct / len(attempts) * 100, 1) if attempts else 0

        # Mastery: questions answered correctly 3+ times
        mastered = sum(1 for q in questions if q.times_correct >= 3)

        # Average time per question
        avg_time = 0
        timed_attempts = [a for a in attempts if a.time_taken and a.time_taken > 0]
        if timed_attempts:
            avg_time = round(sum(a.time_taken for a in timed_attempts) / len(timed_attempts), 1)

        topic_performance.append({
            "id": t.id,
            "name": t.name,
            "icon": t.icon,
            "total_questions": len(questions),
            "attempts": len(attempts),
            "correct": correct,
            "accuracy": accuracy,
            "mastered": mastered,
            "mastery_pct": round(mastered / len(questions) * 100, 1) if questions else 0,
            "avg_time": avg_time
        })

    # Sort to find best and worst
    sorted_by_accuracy = sorted([t for t in topic_performance if t["attempts"] >= 3],
                                 key=lambda x: x["accuracy"], reverse=True)
    best_topic = sorted_by_accuracy[0] if sorted_by_accuracy else None
    worst_topic = sorted_by_accuracy[-1] if sorted_by_accuracy else None

    # Recent activity (last 7 days)
    seven_days_ago = now - timedelta(days=7)
    recent_attempts = db.query(Attempt).filter(Attempt.created_at >= seven_days_ago).all()

    # Daily breakdown for chart
    daily_stats = []
    for i in range(7):
        day = now - timedelta(days=6-i)
        day_start = day.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)

        day_attempts = [a for a in recent_attempts
                       if a.created_at and day_start <= a.created_at < day_end]
        day_correct = sum(1 for a in day_attempts if a.is_correct)

        daily_stats.append({
            "date": day_start.strftime("%a"),
            "attempts": len(day_attempts),
            "correct": day_correct,
            "accuracy": round(day_correct / len(day_attempts) * 100, 1) if day_attempts else 0
        })

    # Difficulty breakdown
    difficulty_stats = []
    for diff_level, diff_name in [(1, "Easy"), (2, "Medium"), (3, "Hard")]:
        diff_questions = db.query(Question).filter(Question.difficulty == diff_level).all()
        if not diff_questions:
            continue
        q_ids = [q.id for q in diff_questions]
        diff_attempts = db.query(Attempt).filter(Attempt.question_id.in_(q_ids)).all()
        diff_correct = sum(1 for a in diff_attempts if a.is_correct)

        difficulty_stats.append({
            "level": diff_level,
            "name": diff_name,
            "total_questions": len(diff_questions),
            "attempts": len(diff_attempts),
            "accuracy": round(diff_correct / len(diff_attempts) * 100, 1) if diff_attempts else 0
        })

    # Streak calculation (consecutive days with activity)
    streak = 0
    check_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
    while True:
        day_start = check_date
        day_end = day_start + timedelta(days=1)
        has_activity = db.query(Attempt).filter(
            Attempt.created_at >= day_start,
            Attempt.created_at < day_end
        ).first()
        if has_activity:
            streak += 1
            check_date -= timedelta(days=1)
        else:
            break

    # Questions needing attention
    weak_questions = db.query(Question).filter(
        Question.times_shown >= 3,
        (Question.times_correct * 1.0 / Question.times_shown) < 0.5
    ).all()

    weak_list = [{
        "id": q.id,
        "text": q.question_text[:80] + "..." if len(q.question_text) > 80 else q.question_text,
        "topic": q.topic.name if q.topic else "Unknown",
        "accuracy": round(q.times_correct / q.times_shown * 100, 1) if q.times_shown > 0 else 0,
        "attempts": q.times_shown
    } for q in weak_questions[:10]]

    return {
        "overview": {
            "total_questions": total_questions,
            "questions_seen": questions_seen,
            "coverage_pct": round(questions_seen / total_questions * 100, 1) if total_questions > 0 else 0,
            "total_attempts": total_attempts,
            "correct_attempts": correct_attempts,
            "overall_accuracy": round(correct_attempts / total_attempts * 100, 1) if total_attempts > 0 else 0,
            "streak": streak
        },
        "topic_performance": topic_performance,
        "best_topic": best_topic,
        "worst_topic": worst_topic,
        "daily_stats": daily_stats,
        "difficulty_stats": difficulty_stats,
        "weak_questions": weak_list
    }


@app.get("/api/quiz")
def get_quiz_questions(
    mode: str = "mixed",
    topic_id: Optional[int] = None,
    count: int = 10,
    db: Session = Depends(get_db)
):
    """
    Modes:
    - mixed: Random questions, weighted by spaced repetition
    - topic: Questions from specific topic
    - mistakes: Only questions answered incorrectly before
    - review: Questions due for review (spaced repetition)
    - new: Questions never seen before
    """
    now = datetime.utcnow()

    if mode == "topic" and topic_id:
        questions = db.query(Question).filter(Question.topic_id == topic_id).all()
    elif mode == "mistakes":
        # Questions with < 50% success rate and seen at least once
        questions = db.query(Question).filter(
            Question.times_shown > 0,
            (Question.times_correct * 1.0 / Question.times_shown) < 0.6
        ).all()
    elif mode == "review":
        questions = db.query(Question).filter(
            or_(
                Question.next_review <= now,
                Question.next_review == None
            ),
            Question.times_shown > 0
        ).all()
    elif mode == "new":
        questions = db.query(Question).filter(Question.times_shown == 0).all()
    else:  # mixed - smart selection
        # Prioritize: 1) Due for review 2) Never seen 3) Weak questions 4) Random
        due = db.query(Question).filter(
            Question.next_review <= now,
            Question.times_shown > 0
        ).all()

        never_seen = db.query(Question).filter(Question.times_shown == 0).all()

        weak = db.query(Question).filter(
            Question.times_shown >= 2,
            (Question.times_correct * 1.0 / Question.times_shown) < 0.5
        ).all()

        all_q = db.query(Question).all()

        # Weight the selection
        questions = []
        questions.extend(due[:count // 3])
        questions.extend(random.sample(never_seen, min(len(never_seen), count // 3)))
        questions.extend(weak[:count // 4])

        remaining = count - len(questions)
        if remaining > 0:
            remaining_q = [q for q in all_q if q not in questions]
            questions.extend(random.sample(remaining_q, min(len(remaining_q), remaining)))

    random.shuffle(questions)
    questions = questions[:count]

    return [{
        "id": q.id,
        "topic_id": q.topic_id,
        "topic_name": q.topic.name if q.topic else "Unknown",
        "difficulty": q.difficulty,
        "question_type": q.question_type,
        "question_text": q.question_text,
        "code_snippet": q.code_snippet,
        "options": {
            "a": q.option_a,
            "b": q.option_b,
            "c": q.option_c,
            "d": q.option_d
        } if q.question_type == "multiple_choice" else None,
        "times_shown": q.times_shown,
        "success_rate": round(q.times_correct / q.times_shown * 100, 1) if q.times_shown > 0 else None
    } for q in questions]


@app.post("/api/answer")
def submit_answer(
    question_id: int,
    answer: str,
    time_taken: int = 0,
    db: Session = Depends(get_db)
):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    is_correct = answer.lower() == question.correct_answer.lower()

    # Record attempt
    attempt = Attempt(
        question_id=question_id,
        user_answer=answer,
        is_correct=is_correct,
        time_taken=time_taken
    )
    db.add(attempt)

    # Update question stats
    question.times_shown += 1
    question.last_shown = datetime.utcnow()

    if is_correct:
        question.times_correct += 1
        # SM-2: Increase interval
        question.ease_factor = max(1.3, question.ease_factor + 0.1)
        question.interval = int(question.interval * question.ease_factor)
    else:
        # SM-2: Reset interval on failure
        question.ease_factor = max(1.3, question.ease_factor - 0.2)
        question.interval = 1

    question.next_review = datetime.utcnow() + timedelta(days=question.interval)

    db.commit()

    return {
        "correct": is_correct,
        "correct_answer": question.correct_answer,
        "explanation": question.explanation,
        "new_interval": question.interval,
        "next_review": question.next_review.isoformat() if question.next_review else None
    }


@app.get("/api/question/{question_id}")
def get_question(question_id: int, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    return {
        "id": question.id,
        "topic_name": question.topic.name if question.topic else "Unknown",
        "difficulty": question.difficulty,
        "question_text": question.question_text,
        "code_snippet": question.code_snippet,
        "options": {
            "a": question.option_a,
            "b": question.option_b,
            "c": question.option_c,
            "d": question.option_d
        },
        "correct_answer": question.correct_answer,
        "explanation": question.explanation
    }


# ============ Coding Problems API ============

@app.get("/api/coding-problems")
def get_coding_problems(
    topic: Optional[str] = None,
    difficulty: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Get all coding problems with optional filters"""
    query = db.query(CodingProblem)

    if topic:
        query = query.filter(CodingProblem.topic == topic)
    if difficulty:
        query = query.filter(CodingProblem.difficulty == difficulty)

    problems = query.all()

    return [{
        "id": p.id,
        "topic": p.topic,
        "difficulty": p.difficulty,
        "time_estimate": p.time_estimate,
        "title": p.title,
        "description": p.description[:150] + "..." if len(p.description) > 150 else p.description,
        "times_attempted": p.times_attempted,
        "times_solved": p.times_solved,
        "is_bookmarked": p.is_bookmarked,
        "success_rate": round(p.times_solved / p.times_attempted * 100, 1) if p.times_attempted > 0 else None
    } for p in problems]


@app.get("/api/coding-problems/topics")
def get_coding_topics(db: Session = Depends(get_db)):
    """Get all unique coding problem topics with counts"""
    problems = db.query(CodingProblem).all()
    topic_counts = {}
    for p in problems:
        if p.topic not in topic_counts:
            topic_counts[p.topic] = {"total": 0, "solved": 0}
        topic_counts[p.topic]["total"] += 1
        if p.times_solved > 0:
            topic_counts[p.topic]["solved"] += 1

    return [{"topic": t, "total": c["total"], "solved": c["solved"]} for t, c in topic_counts.items()]


@app.get("/api/coding-problems/{problem_id}")
def get_coding_problem(problem_id: int, db: Session = Depends(get_db)):
    """Get full details of a coding problem"""
    problem = db.query(CodingProblem).filter(CodingProblem.id == problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    import json
    follow_ups = []
    if problem.follow_up_questions:
        try:
            follow_ups = json.loads(problem.follow_up_questions)
        except:
            follow_ups = []

    return {
        "id": problem.id,
        "topic": problem.topic,
        "difficulty": problem.difficulty,
        "time_estimate": problem.time_estimate,
        "title": problem.title,
        "description": problem.description,
        "starter_code": problem.starter_code,
        "test_cases": problem.test_cases,
        "times_attempted": problem.times_attempted,
        "times_solved": problem.times_solved,
        "is_bookmarked": problem.is_bookmarked,
        "follow_up_questions": follow_ups
    }


@app.get("/api/coding-problems/{problem_id}/solution")
def get_coding_solution(problem_id: int, db: Session = Depends(get_db)):
    """Get the solution for a coding problem (reveals after attempting)"""
    problem = db.query(CodingProblem).filter(CodingProblem.id == problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    return {
        "solution": problem.solution,
        "explanation": problem.explanation
    }


@app.post("/api/coding-problems/{problem_id}/attempt")
def submit_coding_attempt(
    problem_id: int,
    user_code: str = "",
    is_solved: bool = False,
    time_spent: int = 0,
    db: Session = Depends(get_db)
):
    """Record a coding problem attempt"""
    problem = db.query(CodingProblem).filter(CodingProblem.id == problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    # Record attempt
    attempt = CodingAttempt(
        problem_id=problem_id,
        user_code=user_code,
        is_solved=is_solved,
        time_spent=time_spent
    )
    db.add(attempt)

    # Update problem stats
    problem.times_attempted += 1
    problem.last_attempted = datetime.utcnow()
    if is_solved:
        problem.times_solved += 1

    db.commit()

    return {
        "recorded": True,
        "times_attempted": problem.times_attempted,
        "times_solved": problem.times_solved
    }


@app.post("/api/coding-problems/{problem_id}/bookmark")
def toggle_bookmark(problem_id: int, db: Session = Depends(get_db)):
    """Toggle bookmark status for a problem"""
    problem = db.query(CodingProblem).filter(CodingProblem.id == problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    problem.is_bookmarked = not problem.is_bookmarked
    db.commit()

    return {"is_bookmarked": problem.is_bookmarked}


@app.get("/api/coding-stats")
def get_coding_stats(db: Session = Depends(get_db)):
    """Get overall coding problem statistics"""
    total_problems = db.query(CodingProblem).count()
    attempted = db.query(CodingProblem).filter(CodingProblem.times_attempted > 0).count()
    solved = db.query(CodingProblem).filter(CodingProblem.times_solved > 0).count()

    # By difficulty
    diff_stats = []
    for diff_level, diff_name in [(1, "Easy"), (2, "Medium"), (3, "Hard")]:
        total = db.query(CodingProblem).filter(CodingProblem.difficulty == diff_level).count()
        solved_count = db.query(CodingProblem).filter(
            CodingProblem.difficulty == diff_level,
            CodingProblem.times_solved > 0
        ).count()
        if total > 0:
            diff_stats.append({
                "level": diff_level,
                "name": diff_name,
                "total": total,
                "solved": solved_count
            })

    # By topic
    topic_stats = []
    problems = db.query(CodingProblem).all()
    topic_data = {}
    for p in problems:
        if p.topic not in topic_data:
            topic_data[p.topic] = {"total": 0, "solved": 0, "attempted": 0}
        topic_data[p.topic]["total"] += 1
        if p.times_solved > 0:
            topic_data[p.topic]["solved"] += 1
        if p.times_attempted > 0:
            topic_data[p.topic]["attempted"] += 1

    for topic, data in topic_data.items():
        topic_stats.append({
            "topic": topic,
            "total": data["total"],
            "solved": data["solved"],
            "attempted": data["attempted"]
        })

    return {
        "total_problems": total_problems,
        "attempted": attempted,
        "solved": solved,
        "completion_rate": round(solved / total_problems * 100, 1) if total_problems > 0 else 0,
        "difficulty_stats": diff_stats,
        "topic_stats": topic_stats
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
