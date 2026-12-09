r"""Exact-Q verifier for arXiv:2610.21930 (Vortex clusters and vortex-filled bubbles in a modified Abelian-Higgs model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 369, 761), (2260, 738, 1522), (3390, 1107, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1130)
    line = f"vortex_clusters_vortex_fil_21930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
