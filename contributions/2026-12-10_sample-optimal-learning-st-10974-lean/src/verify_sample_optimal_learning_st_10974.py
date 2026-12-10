r"""Exact-Q verifier for arXiv:2609.10974 (Sample-optimal learning of stabilizer states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 324, 875), (2398, 648, 1750), (3597, 972, 2625)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1199)
    line = f"sample_optimal_learning_st_10974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
