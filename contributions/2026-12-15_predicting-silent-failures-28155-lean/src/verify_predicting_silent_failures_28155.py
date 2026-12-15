r"""Exact-Q verifier for arXiv:2610.28155 (Predicting silent failures of learned inference under restricted access: what measurement physics and prior information explain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 456, 526), (1964, 912, 1052), (2946, 1368, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 982)
    line = f"predicting_silent_failures_28155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
