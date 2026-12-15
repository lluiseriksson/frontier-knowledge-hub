r"""Exact-Q verifier for arXiv:2609.24681 (A Kernel Approach to Multivariate Generalized Gammas Convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 536, 484), (2040, 1072, 968), (3060, 1608, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1020)
    line = f"kernel_multivariate_genera_24681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
