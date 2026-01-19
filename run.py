#!/usr/bin/env python3
"""
Quick start script for the Python Interview Quiz app.
Run this to seed the database and start the server.
"""

import subprocess
import sys

def main():
    print("=" * 50)
    print("Python Interview Quiz - EPAM Prep")
    print("=" * 50)

    # Check if database exists and seed if needed
    import os
    if not os.path.exists("quiz.db"):
        print("\n[1/2] Seeding database with questions...")
        from seed_data import seed_database
        seed_database()
    else:
        print("\n[1/2] Database already exists. Skipping seed.")
        print("      (Delete quiz.db to re-seed)")

    print("\n[2/2] Starting server...")
    print("\n" + "=" * 50)
    print("Open http://localhost:8000 in your browser")
    print("Press Ctrl+C to stop")
    print("=" * 50 + "\n")

    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    main()
