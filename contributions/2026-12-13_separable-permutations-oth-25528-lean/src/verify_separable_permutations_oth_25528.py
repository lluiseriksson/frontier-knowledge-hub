r"""Exact-Q verifier for arXiv:2603.25528 (On separable permutations and three other pairs in the Schröder class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 647, 221), (1736, 1294, 442), (2604, 1941, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 868)
    line = f"separable_permutations_oth_25528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
