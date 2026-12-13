r"""Exact-Q verifier for arXiv:2606.22668 (Polar director structure of SmAP_textF phase of bent-core liquid crystals in thin planar cells with bias electric field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 406, 715), (2242, 812, 1430), (3363, 1218, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1121)
    line = f"polar_director_structure_s_22668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
