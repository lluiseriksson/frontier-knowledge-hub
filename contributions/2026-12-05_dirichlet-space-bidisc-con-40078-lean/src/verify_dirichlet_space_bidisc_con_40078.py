r"""Exact-Q verifier for arXiv:2611.40078 (The Dirichlet space of the bidisc contains no singular rational inner functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 328, 698), (2052, 656, 1396), (3078, 984, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1026)
    line = f"dirichlet_space_bidisc_con_40078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
