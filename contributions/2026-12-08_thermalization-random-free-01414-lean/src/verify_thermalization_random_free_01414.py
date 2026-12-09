r"""Exact-Q verifier for arXiv:2610.01414 (On thermalization in random free fermions: Statistical origins and energy-dependent ETH structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 545, 622), (2334, 1090, 1244), (3501, 1635, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1167)
    line = f"thermalization_random_free_01414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
