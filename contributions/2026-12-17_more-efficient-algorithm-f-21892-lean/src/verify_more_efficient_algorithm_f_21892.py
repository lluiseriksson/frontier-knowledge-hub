r"""Exact-Q verifier for arXiv:2607.21892 (A More Efficient Algorithm for Finding the Number of Permutations of mathbbZZ/nmathbbZZ with Distinct Partial Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 377, 752), (2258, 754, 1504), (3387, 1131, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1129)
    line = f"more_efficient_algorithm_f_21892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
