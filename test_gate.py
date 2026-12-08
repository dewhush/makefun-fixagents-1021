from main import ENTRY, OUT, is_valid, main

assert is_valid(ENTRY), ENTRY
assert 1 <= len(ENTRY) <= 200
assert ENTRY.strip()
assert "\n" not in ENTRY and "\r" not in ENTRY

assert is_valid("x" * 200)
for bad in ["", " ", "   \t", "x" * 201, "a\nb", "a\rb", None, 123]:
    assert not is_valid(bad), bad

main()
with open(OUT, "rb") as f:
    assert f.read() == ENTRY.encode("utf-8")

print(f"gate ok: {len(ENTRY)} chars")
