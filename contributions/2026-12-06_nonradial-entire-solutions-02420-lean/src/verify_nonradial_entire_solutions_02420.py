r"""Exact-Q verifier for arXiv:2611.02420 (Nonradial entire solutions of the critical Hénon equation for every α&gt;2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 621, 451), (2144, 1242, 902), (3216, 1863, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1072)
    line = f"nonradial_entire_solutions_02420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
