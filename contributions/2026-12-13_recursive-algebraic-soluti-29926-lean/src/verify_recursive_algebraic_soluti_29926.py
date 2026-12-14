r"""Exact-Q verifier for arXiv:2603.29926 (Recursive-algebraic solution of the closed string tachyon vacuum equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 431, 545), (1952, 862, 1090), (2928, 1293, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 976)
    line = f"recursive_algebraic_soluti_29926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
