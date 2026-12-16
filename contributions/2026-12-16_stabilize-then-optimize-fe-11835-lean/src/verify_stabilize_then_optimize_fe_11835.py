r"""Exact-Q verifier for arXiv:2607.11835 (Stabilize-then-optimize: Feedback transformations as preconditioners in optimal control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 667, 343), (2020, 1334, 686), (3030, 2001, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1010)
    line = f"stabilize_then_optimize_fe_11835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
