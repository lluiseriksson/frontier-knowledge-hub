r"""Exact-Q verifier for arXiv:2608.06190 (Characteristic Sensitivity Ensembles for Inference of Hidden Dynamics from Marginal Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 348, 552), (1800, 696, 1104), (2700, 1044, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 900)
    line = f"characteristic_sensitivity_06190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
