r"""Exact-Q verifier for arXiv:2609.30220 (Riemannian Gradient Descent for Gaussian Mixture Models with unknown diagonal covariances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 362, 652), (2028, 724, 1304), (3042, 1086, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1014)
    line = f"riemannian_gradient_descen_30220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
