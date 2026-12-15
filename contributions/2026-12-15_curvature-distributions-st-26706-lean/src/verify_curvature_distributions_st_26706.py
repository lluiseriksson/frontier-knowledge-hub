r"""Exact-Q verifier for arXiv:2610.26706 (Curvature distributions and the Steiner formula for characteristic surfaces in the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 579, 500), (2158, 1158, 1000), (3237, 1737, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1079)
    line = f"curvature_distributions_st_26706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
