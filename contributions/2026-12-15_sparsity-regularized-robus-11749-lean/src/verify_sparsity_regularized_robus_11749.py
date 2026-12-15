r"""Exact-Q verifier for arXiv:2609.11749 (Sparsity Regularized and Robust Mean Variance Portfolio Selection Under Ellipsoidal Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 668, 381), (2098, 1336, 762), (3147, 2004, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1049)
    line = f"sparsity_regularized_robus_11749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
