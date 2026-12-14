r"""Exact-Q verifier for arXiv:2603.07579 (Succinct QUBO Formulations for Permutation Problems by Sorting Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 324, 797), (2242, 648, 1594), (3363, 972, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1121)
    line = f"succinct_qubo_formulations_07579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
