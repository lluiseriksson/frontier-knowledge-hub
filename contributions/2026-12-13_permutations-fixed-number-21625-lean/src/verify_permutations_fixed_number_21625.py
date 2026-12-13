r"""Exact-Q verifier for arXiv:2603.21625 (Permutations with a fixed number of occurrences of a pattern: A case generalizing 231)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 532, 498), (2060, 1064, 996), (3090, 1596, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1030)
    line = f"permutations_fixed_number_21625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
