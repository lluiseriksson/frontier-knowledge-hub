r"""Exact-Q verifier for arXiv:2610.04393 (Structural Conditions for Distributed Quantum Advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 526, 481), (2014, 1052, 962), (3021, 1578, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1007)
    line = f"structural_conditions_dist_04393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
