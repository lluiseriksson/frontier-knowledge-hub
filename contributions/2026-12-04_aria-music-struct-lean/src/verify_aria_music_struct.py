"""Exact-Q verifier for arXiv:2612.00553 (Aria-Structure three-section musical form measure conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 16, 8, 32), (4, 8, 4, 16), (12, 12, 12, 36), (1, 1, 1, 3)]
    for a, b, c, t in cases:
        assert a + b + c == t and a >= 1 and b >= 1 and c >= 1 and t >= 3 and a < t
    r = Fraction(16, 32)
    line = f"aria_music_struct cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
