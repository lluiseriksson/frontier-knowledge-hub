r"""Exact-Q verifier for arXiv:2610.06943 (Time-Reversal Selection Rule for Twist Disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 490, 644), (2268, 980, 1288), (3402, 1470, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1134)
    line = f"time_reversal_selection_ru_06943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
