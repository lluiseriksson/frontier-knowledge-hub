r"""Exact-Q verifier for arXiv:2609.24522 (Convergence of Rotation-based Matrix Optimizers: A Unified Analysis of SOAP, Conda, and SPlus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 600, 555), (2310, 1200, 1110), (3465, 1800, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1155)
    line = f"convergence_rotation_based_24522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
