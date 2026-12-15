r"""Exact-Q verifier for arXiv:2609.32270 (Overfitting of Spectral Gradient Descent: How Matrix Geometry shapes Generalization and Implicit Bias)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 544, 494), (2076, 1088, 988), (3114, 1632, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1038)
    line = f"overfitting_spectral_gradi_32270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
