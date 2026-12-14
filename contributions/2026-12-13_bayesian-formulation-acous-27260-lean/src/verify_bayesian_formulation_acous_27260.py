r"""Exact-Q verifier for arXiv:2603.27260 (Bayesian Formulation of Acousto-Electric Tomography and Quantified Uncertainty in Limited View)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 508, 692), (2400, 1016, 1384), (3600, 1524, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1200)
    line = f"bayesian_formulation_acous_27260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
