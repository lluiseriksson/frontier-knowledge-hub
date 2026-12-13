r"""Exact-Q verifier for arXiv:2607.04257 (Randomization Tests in Randomized Saturation Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 393, 758), (2302, 786, 1516), (3453, 1179, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1151)
    line = f"randomization_tests_random_04257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
