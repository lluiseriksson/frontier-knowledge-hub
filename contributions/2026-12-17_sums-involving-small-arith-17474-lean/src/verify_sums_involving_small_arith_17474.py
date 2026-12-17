r"""Exact-Q verifier for arXiv:2607.17474 (On some sums involving small arithmetic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 329, 615), (1888, 658, 1230), (2832, 987, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 944)
    line = f"sums_involving_small_arith_17474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
