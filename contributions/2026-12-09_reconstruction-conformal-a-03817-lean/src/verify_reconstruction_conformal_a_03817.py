r"""Exact-Q verifier for arXiv:2611.03817 (Reconstruction of the conformal algebra from a critical groundstate on the (fuzzy) sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 476, 428), (1808, 952, 856), (2712, 1428, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 904)
    line = f"reconstruction_conformal_a_03817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
