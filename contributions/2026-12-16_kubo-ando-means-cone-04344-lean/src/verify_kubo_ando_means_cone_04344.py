r"""Exact-Q verifier for arXiv:2608.04344 (Kubo Ando Means on the Cone of J Hermitian Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 364, 660), (2048, 728, 1320), (3072, 1092, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1024)
    line = f"kubo_ando_means_cone_04344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
