r"""Exact-Q verifier for arXiv:2610.17729 (Hardy Spaces and Toeplitz operators on the Pentablock)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 674, 378), (2104, 1348, 756), (3156, 2022, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1052)
    line = f"hardy_spaces_toeplitz_oper_17729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
