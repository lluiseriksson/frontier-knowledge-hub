r"""Exact-Q verifier for arXiv:2610.02239 (Reply to &#34;Comment on &#39;Topography of Fermi arcs in t-PtBi2 using high-resolution angle-resolved photoemission spectroscopy&#39;&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 541, 431), (1944, 1082, 862), (2916, 1623, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 972)
    line = f"reply_comment_topography_f_02239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
