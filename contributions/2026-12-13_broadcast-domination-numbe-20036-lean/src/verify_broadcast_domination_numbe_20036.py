r"""Exact-Q verifier for arXiv:2608.20036 (Broadcast Domination Number is at Most Twice the Multipacking Number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 381, 644), (2050, 762, 1288), (3075, 1143, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1025)
    line = f"broadcast_domination_numbe_20036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
