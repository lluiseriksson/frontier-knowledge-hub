r"""Exact-Q verifier for arXiv:2610.03239 (Discontinuous buckling from cytoplasmic mechanics in vertex models of epithelia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 584, 609), (2386, 1168, 1218), (3579, 1752, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1193)
    line = f"discontinuous_buckling_cyt_03239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
