"""
List Basics — Warmup exercise to learn Python list operations.

Tasks:
  1. create_matrix(rows, cols, val) → create a rows×cols 2D list filled with val
  2. flatten(matrix)               → flatten a 2D list into a 1D list
  3. rotate_right(lst, k)          → rotate list right by k positions

Examples:
  >>> create_matrix(2, 3, 0)
  [[0, 0, 0], [0, 0, 0]]

  >>> flatten([[1, 2], [3, 4], [5]])
  [1, 2, 3, 4, 5]

  >>> rotate_right([1, 2, 3, 4, 5], 2)
  [4, 5, 1, 2, 3]

Hints:
  - Use list comprehension for create_matrix (be careful with mutable references!)
  - For rotate, think about how k relates to the length of the list
  - Slicing makes rotation elegant: lst[-k:] + lst[:-k]
"""


def create_matrix(rows: int, cols: int, val) -> list[list]:
    return [[val for _ in range(cols)] for _ in range(rows)]


def flatten(matrix: list[list]) -> list:
    return [item for row in matrix for item in row]


def rotate_right(lst: list, k: int) -> list:
    if len(lst) <= 1:
        return lst
    k = k % len(lst)
    return lst[-k:] + lst[:-k] if k else lst


def _run_tests():
    _cases = [
        (create_matrix(2, 3, 0), [[0, 0, 0], [0, 0, 0]], "create_matrix(2,3,0)"),
        (create_matrix(1, 1, 5), [[5]], "create_matrix(1,1,5)"),
        (flatten([[1, 2], [3, 4], [5]]), [1, 2, 3, 4, 5], "flatten([[1,2],[3,4],[5]])"),
        (flatten([]), [], "flatten([])"),
        (rotate_right([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3], "rotate_right([1,2,3,4,5], 2)"),
        (rotate_right([1, 2, 3], 0), [1, 2, 3], "rotate_right([1,2,3], 0)"),
        (rotate_right([1], 5), [1], "rotate_right([1], 5)"),
    ]
    _pass = _fail = 0
    for _result, _expected, _desc in _cases:
        if _result == _expected:
            _pass += 1
        else:
            _fail += 1
            print(f"  FAIL: {_desc}")
            print(f"    Expected: {_expected}")
            print(f"    Got:      {_result}")
    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
