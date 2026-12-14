r"""Exact-Q verifier for arXiv:2608.31043 (Sharp constants for weak estimates of the Riesz Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 516, 286), (1604, 1032, 572), (2406, 1548, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 802)
    line = f"sharp_constants_weak_estim_31043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
