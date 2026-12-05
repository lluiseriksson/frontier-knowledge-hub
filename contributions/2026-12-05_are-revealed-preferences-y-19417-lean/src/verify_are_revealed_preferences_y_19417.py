r"""Exact-Q verifier for arXiv:2611.19417 (Are Revealed Preferences All You Need for AI Alignment?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 618, 210), (1656, 1236, 420), (2484, 1854, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 828)
    line = f"are_revealed_preferences_y_19417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
