# 🧠 DSA-lings

**Learn Data Structures & Algorithms one exercise at a time!**

Inspired by [rustlings](https://github.com/rust-lang/rustlings) and [ziglings](https://github.com/ratfactor/ziglings), DSA-lings guides you through core DSA concepts with small, progressive exercises in Python 3. Each topic starts with a warmup exercise that teaches the fundamentals, then builds up to classic interview problems from the [Blind 75](https://neetcode.io/practice).

## 🚀 Getting Started

```bash
# Set up virtual environment
python3 -m venv .venv
source .venv/bin/activate    # Linux/macOS
# .venv\Scripts\activate     # Windows

# Run your first exercise
python run.py
```

## 📖 How It Works

1. **Run the runner** — it finds your next incomplete exercise
2. **Read the problem** — each file has a description, examples, and hints
3. **Implement the solution** — replace the `# TODO` with your code
4. **Tests run automatically** — when all tests pass, you move on!

## 🛠️ Commands

| Command | Description |
|---------|-------------|
| `python run.py` | Run the next incomplete exercise |
| `python run.py watch` | Watch mode — re-runs on file save |
| `python run.py list` | List all exercises with status |
| `python run.py hint` | Show hints for current exercise |
| `python run.py solution` | Show reference solution for current exercise |
| `python run.py verify` | Verify completed exercises still pass |
| `python run.py reset` | Reset all progress |

## 📚 Topics (63 exercises)

| # | Topic | Exercises | Key Concepts |
|---|-------|-----------|--------------|
| 01 | Arrays & Hashing | 7 | Lists, dicts, sets, frequency counting |
| 02 | Two Pointers | 4 | Opposite-end pointers, sorted arrays |
| 03 | Sliding Window | 4 | Fixed/variable windows, substring problems |
| 04 | Stack | 3 | LIFO, matching, monotonic stacks |
| 05 | Binary Search | 3 | Search spaces, rotated arrays |
| 06 | Linked List | 5 | Pointer manipulation, fast/slow pointers |
| 07 | Trees | 7 | Traversals, BST properties, recursion |
| 08 | Tries | 2 | Prefix trees, word lookups |
| 09 | Heap / Priority Queue | 3 | Min/max heaps, top-K problems |
| 10 | Backtracking | 3 | Recursion, combinations, pruning |
| 11 | Graphs | 5 | BFS, DFS, topological sort |
| 12 | Dynamic Programming | 7 | Memoization, tabulation, subproblems |
| 13 | Greedy | 3 | Local optimums, Kadane's algorithm |
| 14 | Intervals | 3 | Sorting, merging, overlap detection |
| 15 | Bit Manipulation | 4 | Bitwise ops, masks, XOR tricks |

## 💡 Tips

- **Start with `watch` mode** for the best experience: `python run.py watch`
- Each exercise file is self-contained — open it in your editor and read the docstring
- Warmup exercises (marked "basics") teach the building blocks before harder problems
- Use `python run.py hint` if you're stuck, or `python run.py solution` to peek at the answer
- You can run any exercise directly: `python exercises/01_arrays_and_hashing/01_list_basics.py`

## 📁 Project Structure

```
dsa-lings/
├── run.py              # Runner script (like rustlings)
├── README.md
├── .progress.json      # Your progress (auto-generated)
├── exercises/          # Exercise stubs with TODOs
│   └── ...
└── solutions/          # Reference solutions (peek when stuck)
    ├── 01_arrays_and_hashing/
    │   ├── 01_list_basics.py        # Warmup
    │   ├── 02_hash_map_basics.py    # Warmup
    │   ├── 03_contains_duplicate.py
    │   └── ...
    ├── 02_two_pointers/
    │   └── ...
    └── ...
```

Happy learning! 🎉
