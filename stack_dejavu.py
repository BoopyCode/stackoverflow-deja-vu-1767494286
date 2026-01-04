#!/usr/bin/env python3
"""StackOverflow Déjà Vu - Because you've definitely solved this before."""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

DB_FILE = Path.home() / '.stack_dejavu.json'

# Your brain: "I'll remember this solution!"
# Also your brain: "What was that magic search term again?"

def load_db():
    """Loads your forgotten wisdom from the digital void."""
    if DB_FILE.exists():
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return []

def save_db(db):
    """Saves your future self from your past self's mistakes."""
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2)

def add_solution(problem, solution, search_terms):
    """Records another solution you'll definitely forget."""
    db = load_db()
    entry = {
        'problem': problem,
        'solution': solution,
        'search_terms': search_terms,
        'timestamp': datetime.now().isoformat(),
        'times_forgotten': 0  # Optimistic counter
    }
    db.append(entry)
    save_db(db)
    print(f"✓ Added: '{problem[:50]}...' (You'll thank me later)")

def search_solutions(query):
    """Searches your own brain, but better organized."""
    db = load_db()
    results = []
    for entry in db:
        if (query.lower() in entry['problem'].lower() or
            query.lower() in ' '.join(entry['search_terms']).lower()):
            results.append(entry)
            entry['times_forgotten'] += 1  # Face it, you forgot
    
    if results:
        save_db(db)  # Update the "forgotten" counter
        print(f"\n🎉 Found {len(results)} solution(s) you already knew:\n")
        for i, entry in enumerate(results, 1):
            print(f"{i}. {entry['problem'][:60]}...")
            print(f"   Search terms: {', '.join(entry['search_terms'])}")
            print(f"   Times forgotten: {entry['times_forgotten']}")
            print()
    else:
        print("\n🤷 No déjà vu here. Time to ask the internet again!")

def main():
    """The main event: where past you meets future you."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Add:    python stack_dejavu.py add "problem" "solution" "term1,term2"")
        print("  Search: python stack_dejavu.py search "query"")
        return
    
    command = sys.argv[1]
    
    if command == 'add' and len(sys.argv) == 5:
        add_solution(sys.argv[2], sys.argv[3], sys.argv[4].split(','))
    elif command == 'search' and len(sys.argv) == 3:
        search_solutions(sys.argv[2])
    else:
        print("Invalid command. Your confusion has been logged (not really).")

if __name__ == '__main__':
    main()
