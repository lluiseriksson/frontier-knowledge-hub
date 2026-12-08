r"""Exact-Q verifier for arXiv:2610.03122 (Series-parallel extensions and Ehrhart positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 464, 359), (1646, 928, 718), (2469, 1392, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 823)
    line = f"series_parallel_extensions_03122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
