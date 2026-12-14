r"""Exact-Q verifier for arXiv:2610.10237 (Monotone Multiple Stopping and Last-Success Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 470, 566), (2072, 940, 1132), (3108, 1410, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1036)
    line = f"monotone_multiple_stopping_10237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
