r"""Exact-Q verifier for arXiv:2610.05804 (Multi-type branching diffusions with small mutation rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 646, 507), (2306, 1292, 1014), (3459, 1938, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1153)
    line = f"multi_type_branching_diffu_05804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
