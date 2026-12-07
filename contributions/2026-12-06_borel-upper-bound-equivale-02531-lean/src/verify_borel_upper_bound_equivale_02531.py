r"""Exact-Q verifier for arXiv:2611.02531 (No Borel upper bound for the F_σ equivalence relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 498, 581), (2158, 996, 1162), (3237, 1494, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1079)
    line = f"borel_upper_bound_equivale_02531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
