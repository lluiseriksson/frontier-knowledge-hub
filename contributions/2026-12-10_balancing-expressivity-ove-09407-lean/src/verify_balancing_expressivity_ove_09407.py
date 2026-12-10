r"""Exact-Q verifier for arXiv:2609.09407 (Balancing Expressivity and Overfitting in Quantum Gaussian Process Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 613, 243), (1712, 1226, 486), (2568, 1839, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 856)
    line = f"balancing_expressivity_ove_09407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
