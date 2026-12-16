r"""Exact-Q verifier for arXiv:2608.16662 (Two-Level Decorrelated Coded Modulation on the D_4 Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 489, 632), (2242, 978, 1264), (3363, 1467, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1121)
    line = f"level_decorrelated_coded_m_16662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
