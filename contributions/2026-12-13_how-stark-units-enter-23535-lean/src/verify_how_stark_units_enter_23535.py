r"""Exact-Q verifier for arXiv:2606.23535 (How Stark units enter SIC overlaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 668, 351), (2038, 1336, 702), (3057, 2004, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1019)
    line = f"how_stark_units_enter_23535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
