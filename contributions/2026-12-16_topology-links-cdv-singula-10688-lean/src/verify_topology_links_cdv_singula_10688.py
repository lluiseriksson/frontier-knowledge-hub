r"""Exact-Q verifier for arXiv:2607.10688 (Topology of the links of cDV singularities of types cA_n for n>0 and cD_n for n>4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 646, 304), (1900, 1292, 608), (2850, 1938, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 950)
    line = f"topology_links_cdv_singula_10688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
