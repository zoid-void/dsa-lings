#!/usr/bin/env python3
"""
dsa-lings: Learn Data Structures & Algorithms one exercise at a time!

Usage:
    python run.py              Run the next incomplete exercise
    python run.py watch        Watch mode - re-run on file changes
    python run.py list         List all exercises and their status
    python run.py verify       Verify all completed exercises still pass
    python run.py reset        Reset all progress
    python run.py hint         Show hint for current exercise
    python run.py solution     Show reference solution for current exercise
"""

import os
import sys
import time
import json
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).parent
EXERCISES_DIR = BASE_DIR / "exercises"
SOLUTIONS_DIR = BASE_DIR / "solutions"
PROGRESS_FILE = BASE_DIR / ".progress.json"

# ANSI colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

LOGO = rf"""
{CYAN}{BOLD}    ____  _____ ___         __ _                 
   / __ \/ ___//   |       / /(_)____  ____ ______
  / / / /\__ \/ /| |______/ // / __ \/ __ `/ ___/
 / /_/ /___/ / ___ /_____/ // / / / / /_/ (__  ) 
/_____//____/_/  |_|    /_//_/_/ /_/\__, /____/  
                                   /____/         {RESET}
{DIM}  Learn Data Structures & Algorithms one exercise at a time!{RESET}
"""


def get_exercises():
    """Get all exercise files in order."""
    exercises = []
    if not EXERCISES_DIR.exists():
        return exercises
    for topic_dir in sorted(EXERCISES_DIR.iterdir()):
        if not topic_dir.is_dir() or topic_dir.name.startswith(("_", ".")):
            continue
        for ex_file in sorted(topic_dir.iterdir()):
            if ex_file.suffix == ".py" and not ex_file.name.startswith("_"):
                exercises.append(ex_file)
    return exercises


def get_exercise_info(filepath):
    """Extract exercise docstring."""
    with open(filepath) as f:
        content = f.read()
    for quote in ['"""', "'''"]:
        if content.startswith(quote):
            end = content.find(quote, len(quote))
            if end != -1:
                return content[len(quote) : end].strip()
    return "No description available."


def get_hint(filepath):
    """Extract hints from exercise docstring."""
    info = get_exercise_info(filepath)
    hints = []
    in_hints = False
    for line in info.split("\n"):
        stripped = line.strip()
        if stripped.lower().startswith("hint"):
            in_hints = True
            # Single-line hint
            after = stripped.split(":", 1)
            if len(after) > 1 and after[1].strip():
                hints.append(after[1].strip())
            continue
        if in_hints:
            if stripped.startswith("- "):
                hints.append(stripped[2:])
            elif stripped.startswith("* "):
                hints.append(stripped[2:])
            elif stripped and not stripped.startswith(("Example", ">>>")):
                hints.append(stripped)
            elif not stripped:
                continue
            else:
                break
    return hints


def has_todo(filepath):
    """Check if exercise still has TODO markers."""
    with open(filepath) as f:
        content = f.read()
    return "# TODO" in content


def run_exercise(filepath):
    """Run an exercise and return (success, output)."""
    try:
        result = subprocess.run(
            [sys.executable, str(filepath)],
            capture_output=True,
            text=True,
            timeout=10,
        )
        output = (result.stdout + result.stderr).strip()
        return result.returncode == 0, output
    except subprocess.TimeoutExpired:
        return False, "⏰ Exercise timed out (10s limit). Check for infinite loops."
    except Exception as e:
        return False, f"Error running exercise: {e}"


def load_progress():
    """Load progress from file."""
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE) as f:
            return json.load(f)
    return {"completed": []}


def save_progress(progress):
    """Save progress to file."""
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f, indent=2)


def rel(filepath):
    """Get path relative to base dir."""
    return str(filepath.relative_to(BASE_DIR))


def find_next_exercise(exercises, progress):
    """Find the next incomplete exercise."""
    completed = set(progress.get("completed", []))
    for ex in exercises:
        if rel(ex) not in completed:
            return ex
    return None


def topic_name(filepath):
    """Get human-readable topic name."""
    name = filepath.parent.name
    parts = name.split("_", 1)
    return parts[1].replace("_", " ").title() if len(parts) > 1 else name


def exercise_name(filepath):
    """Get human-readable exercise name."""
    name = filepath.stem
    parts = name.split("_", 1)
    return parts[1].replace("_", " ").title() if len(parts) > 1 else name


def display_exercise_header(filepath, exercises, progress):
    """Display exercise header info."""
    idx = exercises.index(filepath) + 1
    total = len(exercises)
    completed = len(progress.get("completed", []))

    print(f"\n{BOLD}{CYAN}📝 Exercise {idx}/{total}: {exercise_name(filepath)}{RESET}")
    print(f"{DIM}   Topic: {topic_name(filepath)}{RESET}")
    print(f"{DIM}   File:  {rel(filepath)}{RESET}")
    print()

    info = get_exercise_info(filepath)
    in_hints = False
    for line in info.split("\n"):
        if line.strip().lower().startswith("hint"):
            in_hints = True
            continue
        if in_hints:
            continue
        print(f"   {line}")
    print()


def display_result(success, output, filepath):
    """Display test results."""
    if success:
        print(f"   {GREEN}{BOLD}✅ All tests passed! Moving to next exercise...{RESET}")
    elif has_todo(filepath):
        print(
            f"   {YELLOW}📝 This exercise has TODOs. Edit the file and implement the solution!{RESET}"
        )
        print(f"   {DIM}   Open: {rel(filepath)}{RESET}")
    else:
        print(f"   {RED}❌ Tests failed:{RESET}")
        for line in output.strip().split("\n"):
            print(f"      {RED}{line}{RESET}")
    print()


def display_progress_bar(exercises, progress):
    """Display progress bar."""
    completed = len(progress.get("completed", []))
    total = len(exercises)
    pct = (completed / total * 100) if total > 0 else 0
    bar_width = 30
    filled = int(bar_width * completed / total) if total > 0 else 0
    bar = "█" * filled + "░" * (bar_width - filled)
    color = GREEN if completed == total else CYAN
    print(f"   {color}Progress: [{bar}] {completed}/{total} ({pct:.1f}%){RESET}\n")


# ── Commands ──────────────────────────────────────────────────────────


def cmd_next():
    """Run the next incomplete exercise."""
    print(LOGO)
    exercises = get_exercises()
    if not exercises:
        print(f"   {RED}No exercises found in {EXERCISES_DIR}{RESET}")
        return 1

    progress = load_progress()
    exercise = find_next_exercise(exercises, progress)

    if exercise is None:
        print(f"   {GREEN}{BOLD}🎉 Congratulations! You've completed all exercises!{RESET}")
        display_progress_bar(exercises, progress)
        return 0

    display_exercise_header(exercise, exercises, progress)
    success, output = run_exercise(exercise)
    display_result(success, output, exercise)

    if success:
        progress["completed"].append(rel(exercise))
        save_progress(progress)

    display_progress_bar(exercises, progress)
    return 0 if success else 1


def cmd_watch():
    """Watch mode - re-run on file changes."""
    print(LOGO)
    exercises = get_exercises()
    if not exercises:
        print(f"   {RED}No exercises found.{RESET}")
        return 1

    progress = load_progress()
    print(f"   {MAGENTA}{BOLD}👀 Watch mode active. Edit exercises and save to check.{RESET}")
    print(f"   {DIM}   Press Ctrl+C to quit.{RESET}\n")
    display_progress_bar(exercises, progress)

    last_mtime = {}

    def get_mtime(filepath):
        try:
            return filepath.stat().st_mtime
        except OSError:
            return 0

    # Initialize mtimes
    for ex in exercises:
        last_mtime[str(ex)] = get_mtime(ex)

    try:
        while True:
            progress = load_progress()
            exercise = find_next_exercise(exercises, progress)

            if exercise is None:
                print(
                    f"\r   {GREEN}{BOLD}🎉 All exercises completed! Great job!{RESET}   "
                )
                display_progress_bar(exercises, progress)
                return 0

            current_mtime = get_mtime(exercise)
            if current_mtime != last_mtime.get(str(exercise), 0):
                last_mtime[str(exercise)] = current_mtime

                # Clear screen
                print("\033[2J\033[H", end="")
                print(LOGO)
                print(
                    f"   {MAGENTA}{BOLD}👀 Watch mode{RESET} {DIM}(Ctrl+C to quit){RESET}\n"
                )

                display_exercise_header(exercise, exercises, progress)
                success, output = run_exercise(exercise)
                display_result(success, output, exercise)

                if success:
                    progress["completed"].append(rel(exercise))
                    save_progress(progress)
                    print(
                        f"   {GREEN}⏭️  Advancing to next exercise in 2 seconds...{RESET}\n"
                    )

                display_progress_bar(exercises, progress)

            time.sleep(0.5)

    except KeyboardInterrupt:
        print(f"\n\n   {DIM}Bye! Keep practicing! 👋{RESET}\n")
        return 0


def cmd_list():
    """List all exercises and their status."""
    print(LOGO)
    exercises = get_exercises()
    progress = load_progress()
    completed_set = set(progress.get("completed", []))

    current_topic = None
    for ex in exercises:
        t = topic_name(ex)
        if t != current_topic:
            current_topic = t
            print(f"\n   {BOLD}{BLUE}── {t} ──{RESET}")

        r = rel(ex)
        if r in completed_set:
            status = f"{GREEN}✅{RESET}"
        else:
            status = f"{DIM}⬚ {RESET}"

        name = exercise_name(ex)
        print(f"   {status} {name:<45} {DIM}{r}{RESET}")

    print()
    display_progress_bar(exercises, progress)


def cmd_verify():
    """Verify all completed exercises still pass."""
    print(LOGO)
    exercises = get_exercises()
    progress = load_progress()
    completed = progress.get("completed", [])

    if not completed:
        print(f"   {YELLOW}No completed exercises to verify.{RESET}\n")
        return 0

    print(f"   {CYAN}Verifying {len(completed)} completed exercises...{RESET}\n")
    broken = []
    for r in completed:
        filepath = BASE_DIR / r
        if not filepath.exists():
            broken.append((r, "File not found"))
            continue
        success, output = run_exercise(filepath)
        if success:
            print(f"   {GREEN}✅ {r}{RESET}")
        else:
            print(f"   {RED}❌ {r}{RESET}")
            broken.append((r, output))

    if broken:
        print(f"\n   {RED}{BOLD}⚠️  {len(broken)} exercise(s) no longer pass!{RESET}")
        for r, msg in broken:
            print(f"      {RED}{r}: {msg[:80]}{RESET}")
        return 1
    else:
        print(f"\n   {GREEN}{BOLD}✅ All completed exercises verified!{RESET}\n")
        return 0


def cmd_reset():
    """Reset all progress."""
    if PROGRESS_FILE.exists():
        PROGRESS_FILE.unlink()
    print(f"\n   {YELLOW}Progress reset. Start fresh with: python run.py{RESET}\n")
    return 0


def solution_path_for(exercise_path):
    """Map an exercise path to its corresponding solution path."""
    rel_to_ex = exercise_path.relative_to(EXERCISES_DIR)
    return SOLUTIONS_DIR / rel_to_ex


def cmd_solution():
    """Show reference solution for current exercise."""
    exercises = get_exercises()
    progress = load_progress()
    exercise = find_next_exercise(exercises, progress)

    if exercise is None:
        print(f"\n   {GREEN}All exercises completed! No solution needed.{RESET}\n")
        return 0

    sol = solution_path_for(exercise)
    if not sol.exists():
        print(f"\n   {RED}No solution found for:{RESET} {rel(exercise)}")
        print(f"   {DIM}Expected: {sol.relative_to(BASE_DIR)}{RESET}\n")
        return 1

    name = exercise_name(exercise)
    print(f"\n   {BOLD}{CYAN}📘 Solution: {name}{RESET}")
    print(f"   {DIM}Exercise: {rel(exercise)}{RESET}")
    print(f"   {DIM}Solution: {sol.relative_to(BASE_DIR)}{RESET}\n")

    with open(sol) as f:
        content = f.read()

    # Print only the function/class implementations (skip docstring and tests)
    lines = content.split("\n")
    in_docstring = False
    in_tests = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('"""') or stripped.startswith("'''"):
            in_docstring = not in_docstring
            continue
        if in_docstring:
            continue
        if stripped.startswith("def _run_tests") or stripped.startswith("if __name__"):
            in_tests = True
            continue
        if in_tests:
            continue
        print(f"   {line}")

    print()
    return 0


def cmd_hint():
    """Show hint for current exercise."""
    exercises = get_exercises()
    progress = load_progress()
    exercise = find_next_exercise(exercises, progress)

    if exercise is None:
        print(f"\n   {GREEN}All exercises completed! No hints needed.{RESET}\n")
        return 0

    hints = get_hint(exercise)
    name = exercise_name(exercise)
    print(f"\n   {BOLD}{CYAN}💡 Hints for: {name}{RESET}\n")
    if hints:
        for i, hint in enumerate(hints, 1):
            print(f"   {YELLOW}{i}. {hint}{RESET}")
    else:
        print(f"   {DIM}No hints available for this exercise.{RESET}")
    print()
    return 0


def main():
    commands = {
        "next": cmd_next,
        "watch": cmd_watch,
        "list": cmd_list,
        "verify": cmd_verify,
        "reset": cmd_reset,
        "hint": cmd_hint,
        "solution": cmd_solution,
    }

    if len(sys.argv) < 2:
        return cmd_next()

    cmd = sys.argv[1].lower()
    if cmd in ("-h", "--help", "help"):
        print(__doc__)
        return 0

    if cmd not in commands:
        print(f"\n   {RED}Unknown command: {cmd}{RESET}")
        print(f"   Available: {', '.join(commands.keys())}\n")
        return 1

    return commands[cmd]()


if __name__ == "__main__":
    sys.exit(main() or 0)
