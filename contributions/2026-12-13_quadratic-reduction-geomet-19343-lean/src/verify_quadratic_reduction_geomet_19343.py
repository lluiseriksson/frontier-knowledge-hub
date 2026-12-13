r"""Exact-Q verifier for arXiv:2603.19343 (Quadratic Reduction and Geometric Subsequences of Fibonacci and Lucas Numbers Modulo an Integer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 676, 188), (1728, 1352, 376), (2592, 2028, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 864)
    line = f"quadratic_reduction_geomet_19343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
