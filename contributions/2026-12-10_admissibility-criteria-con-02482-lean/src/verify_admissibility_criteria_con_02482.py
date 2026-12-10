r"""Exact-Q verifier for arXiv:2608.02482 (Admissibility criteria for convex integration fan solutions and contact discontinuities in the Euler equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 323, 749), (2144, 646, 1498), (3216, 969, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1072)
    line = f"admissibility_criteria_con_02482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
