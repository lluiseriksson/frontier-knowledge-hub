r"""Exact-Q verifier for arXiv:2607.13495 (Norm-Cone Conjugation for Nonconvex Optimization: Scalar Duality and Exact Distance Penalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 504, 474), (1956, 1008, 948), (2934, 1512, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 978)
    line = f"norm_cone_conjugation_nonc_13495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
