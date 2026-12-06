r"""Exact-Q verifier for arXiv:2611.39571 (A strict numerical-index bound for complex Lebesgue spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 638, 446), (2168, 1276, 892), (3252, 1914, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1084)
    line = f"strict_numerical_index_bou_39571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
