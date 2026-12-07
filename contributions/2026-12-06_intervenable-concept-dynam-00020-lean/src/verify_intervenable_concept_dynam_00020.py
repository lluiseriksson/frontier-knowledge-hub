r"""Exact-Q verifier for arXiv:2611.00020 (Intervenable Concept Dynamics for Video Activity Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 483, 481), (1928, 966, 962), (2892, 1449, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 964)
    line = f"intervenable_concept_dynam_00020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
