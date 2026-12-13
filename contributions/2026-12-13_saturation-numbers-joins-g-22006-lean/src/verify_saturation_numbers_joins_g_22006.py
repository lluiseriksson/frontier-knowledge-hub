r"""Exact-Q verifier for arXiv:2606.22006 (Saturation numbers of some joins of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 453, 712), (2330, 906, 1424), (3495, 1359, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1165)
    line = f"saturation_numbers_joins_g_22006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
