import sys


def main():
    print(f"Python version: {sys.version}")

    from fast_collections import Trie

    t = Trie()

    # Insert
    t.insert("hello")

    # Contains
    assert "hello" in t, "contains(hello)"

    assert t.starts_with("hel"), "starts_with(hel)"


if __name__ == "__main__":
    main()
