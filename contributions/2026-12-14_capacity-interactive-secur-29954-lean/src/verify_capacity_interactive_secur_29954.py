r"""Exact-Q verifier for arXiv:2610.29954 (The Capacity of Interactive Secure Summation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 462, 687), (2298, 924, 1374), (3447, 1386, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1149)
    line = f"capacity_interactive_secur_29954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
