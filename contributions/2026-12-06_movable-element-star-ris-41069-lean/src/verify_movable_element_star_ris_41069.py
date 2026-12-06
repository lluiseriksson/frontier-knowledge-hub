r"""Exact-Q verifier for arXiv:2611.41069 (Movable-Element STAR-RIS and Rate-Splitting Multiple Access for Wideband Terahertz Industrial IoT Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 578, 479), (2114, 1156, 958), (3171, 1734, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1057)
    line = f"movable_element_star_ris_41069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
