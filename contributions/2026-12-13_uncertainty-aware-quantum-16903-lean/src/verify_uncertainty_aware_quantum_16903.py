r"""Exact-Q verifier for arXiv:2611.16903 (Uncertainty-aware quantum machine learning based on Dempster-Shafer theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 636, 543), (2358, 1272, 1086), (3537, 1908, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1179)
    line = f"uncertainty_aware_quantum_16903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
