"""
Implement Trie (Prefix Tree)

A Trie is a tree-like data structure for efficient prefix-based lookups.
Each node represents a character, and paths from root to marked nodes form
stored words.

Implement the Trie class with:
  insert(word)        → Insert a word into the trie.
  search(word)        → Return True if the exact word is in the trie.
  starts_with(prefix) → Return True if any inserted word starts with prefix.

Example:
  t = Trie()
  t.insert("apple")
  t.search("apple")   → True
  t.search("app")     → False  (not a complete word)
  t.starts_with("app") → True  ("apple" starts with "app")
  t.insert("app")
  t.search("app")     → True   (now "app" is a word too)

Hints:
  - Each trie node has a dict of children and a boolean marking end of word
  - Insert: create child nodes for each character if they don't exist
  - Search: follow characters down; return the end-of-word flag at the last char
  - starts_with: like search but don't need the end-of-word check
"""


class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False

    def insert(self, word):
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Trie()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        node = self
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end

    def starts_with(self, prefix):
        node = self
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True


def _run_tests():
    _pass = _fail = 0

    def _check(result, expected, desc):
        nonlocal _pass, _fail
        if result == expected:
            _pass += 1
        else:
            _fail += 1
            print(f"  FAIL: {desc}")
            print(f"    Expected: {expected}")
            print(f"    Got:      {result}")

    t = Trie()
    t.insert("apple")
    _check(t.search("apple"), True, "search 'apple' after insert")
    _check(t.search("app"), False, "search 'app' — not inserted yet")
    _check(t.starts_with("app"), True, "starts_with 'app'")
    t.insert("app")
    _check(t.search("app"), True, "search 'app' after insert")

    t2 = Trie()
    t2.insert("hello")
    t2.insert("help")
    _check(t2.starts_with("hel"), True, "starts_with 'hel'")
    _check(t2.search("hel"), False, "search 'hel' — not a word")
    _check(t2.search("help"), True, "search 'help'")
    _check(t2.search("world"), False, "search 'world' — never inserted")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
