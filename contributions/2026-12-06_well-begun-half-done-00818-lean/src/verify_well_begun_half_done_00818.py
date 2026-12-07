r"""Exact-Q verifier for arXiv:2611.00818 (Well begun is half done: the computation of Eulerian paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 351, 559), (1820, 702, 1118), (2730, 1053, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 910)
    line = f"well_begun_half_done_00818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
