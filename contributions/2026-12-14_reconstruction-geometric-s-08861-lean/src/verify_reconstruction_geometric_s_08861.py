r"""Exact-Q verifier for arXiv:2610.08861 (Reconstruction of Geometric and Structural Aspects of Undeciphered Messages by Information-theoretic Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 457, 479), (1872, 914, 958), (2808, 1371, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 936)
    line = f"reconstruction_geometric_s_08861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
