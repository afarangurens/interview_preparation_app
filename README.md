# Python Interview Quiz - EPAM Prep

A gamified web application for preparing for Senior Python Developer interviews. Features multiple choice questions, coding problems, spaced repetition learning, and performance tracking.

## Features

- **Multiple Choice Quiz**: 119 curated questions across 12 Python topics
- **Coding Problems**: 37 practical coding challenges (decorators, context managers, generators, OOP, etc.)
- **Spaced Repetition**: SM-2 algorithm for optimal review scheduling
- **Performance Dashboard**: Track progress with charts and statistics
- **Topic-based Practice**: Focus on specific areas that need improvement
- **Mistake Review**: Practice questions you've gotten wrong

## Topics Covered

### Quiz Questions
- Python Basics & Syntax
- Data Structures (lists, dicts, sets, tuples)
- Object-Oriented Programming
- Decorators & Closures
- Generators & Iterators
- Context Managers
- Concurrency (threading, asyncio, multiprocessing)
- Error Handling & Exceptions
- Testing & Debugging
- Memory Management & GC
- Metaclasses & Descriptors
- Design Patterns

### Coding Problems
- Decorators (retry, timing, memoization, type validation)
- Context Managers (atomic file write, exception suppressor)
- Generators (pagination, pipelines, lazy evaluation)
- OOP Design (LRU cache, singleton, plugin system, state machine)
- Data Structures (trie, priority queue, circular buffer, TTL cache)
- Concurrency (thread-safe counter, producer-consumer)
- Testing (mocking, fixtures)
- API Design (rate limiter, REST client with retry)

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, SQLite
- **Frontend**: Jinja2 templates, vanilla JavaScript, Chart.js
- **Algorithm**: SM-2 spaced repetition

## Setup

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone or download this repository:
   ```bash
   cd epam
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv

   # On Linux/macOS:
   source .venv/bin/activate

   # On Windows:
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install fastapi uvicorn sqlalchemy jinja2 python-multipart
   ```

4. Run the application:
   ```bash
   python run.py
   ```

5. Open your browser and go to:
   ```
   http://localhost:8000
   ```

## Usage

### Quick Start
The `run.py` script automatically:
- Creates the SQLite database if it doesn't exist
- Seeds it with all questions and coding problems
- Starts the web server on port 8000

### Re-seeding the Database
To reset and re-seed the database with fresh data:
```bash
rm quiz.db
python run.py
```

### Study Modes

1. **Dashboard**: View overall progress, topic performance, and streak stats
2. **Quiz Mode**: Answer multiple choice questions with immediate feedback
3. **Coding Problems**: Practice writing Python code with test cases
4. **Review Mistakes**: Focus on questions you've answered incorrectly

## Project Structure

```
epam/
├── main.py           # FastAPI routes and API endpoints
├── models.py         # SQLAlchemy database models
├── seed_data.py      # Question and problem data
├── run.py            # Quick start script
├── templates/
│   └── index.html    # Single-page frontend
├── quiz.db           # SQLite database (auto-generated)
└── README.md         # This file
```

## API Endpoints

### Quiz
- `GET /api/topics` - List all topics with question counts
- `GET /api/questions` - Get questions (with filters)
- `POST /api/attempt` - Record an answer attempt
- `GET /api/stats` - Get overall statistics

### Coding Problems
- `GET /api/coding-problems` - List problems (with filters)
- `GET /api/coding-problems/{id}` - Get problem details
- `GET /api/coding-problems/{id}/solution` - Reveal solution
- `POST /api/coding-problems/{id}/attempt` - Record attempt
- `POST /api/coding-problems/{id}/bookmark` - Toggle bookmark
- `GET /api/coding-stats` - Get coding problem statistics

## License

MIT
