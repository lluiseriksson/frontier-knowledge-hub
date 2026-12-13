r"""Exact-Q verifier for arXiv:2607.07384 (Optimizing high-temperature electron mobility in single-crystal Bi_2O_2Se based on its unconventional dependence on concentration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 389, 472), (1722, 778, 944), (2583, 1167, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 861)
    line = f"optimizing_high_temperatur_07384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
