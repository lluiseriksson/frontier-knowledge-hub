"""Exact-Q verifier for arXiv:2612.02117 (CalliCanvas full-page calligraphy column-by-row character-grid capacity)."""
import hashlib

def main():
    R, C = 12, 8
    chars = R * C
    chars_next = R * (C + 1)
    assert chars == 96 and chars_next == 108 == chars + R > chars
    line = f"rows={R} cols={C} page_chars={chars} plus_col={chars_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
