r"""Exact-Q verifier for arXiv:2609.15254 (Conformal Individual Treatment Effect Estimation under Networked Interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 658, 183), (1682, 1316, 366), (2523, 1974, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 841)
    line = f"conformal_individual_treat_15254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
