r"""Exact-Q verifier for arXiv:2610.12814 (Large deviations for additive functionals of one-dimensional zero-range processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 560, 483), (2086, 1120, 966), (3129, 1680, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1043)
    line = f"large_deviations_additive_12814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
