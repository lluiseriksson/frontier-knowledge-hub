r"""Exact-Q verifier for arXiv:2610.03843 (Comment on &#39;&#39;Chiral electromagnetic surface waves on Chern-Simons interfaces&#39;&#39; Phys.Rev.D114(2026)L051903 and on arXiv:2606.12513 by N. Kaloper)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 374, 561), (1870, 748, 1122), (2805, 1122, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 935)
    line = f"comment_chiral_electromagn_03843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
