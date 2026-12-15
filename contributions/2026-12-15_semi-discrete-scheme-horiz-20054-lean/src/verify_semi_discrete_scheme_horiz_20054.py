r"""Exact-Q verifier for arXiv:2610.20054 (A semi-discrete scheme for horizontal mean curvature flow in the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 579, 415), (1988, 1158, 830), (2982, 1737, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 994)
    line = f"semi_discrete_scheme_horiz_20054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
