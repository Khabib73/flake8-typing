from fast_collections import Trie


def test_create_trie():
    t = Trie()
    t.insert("hello")
    assert "hello" in t, "contains(hello)"
    assert t.starts_with("hel"), "starts_with(hel)"
