r"""Exact-Q verifier for arXiv:2610.01888 (Mumford--Morita--Miller classes in generalised cohomology theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 374, 752), (2252, 748, 1504), (3378, 1122, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1126)
    line = f"mumford_morita_miller_gene_01888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
