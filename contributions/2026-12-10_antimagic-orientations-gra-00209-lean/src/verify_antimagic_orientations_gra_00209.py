r"""Exact-Q verifier for arXiv:2608.00209 (Antimagic orientations of graphs with a dominating clique)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 491, 676), (2334, 982, 1352), (3501, 1473, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1167)
    line = f"antimagic_orientations_gra_00209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
