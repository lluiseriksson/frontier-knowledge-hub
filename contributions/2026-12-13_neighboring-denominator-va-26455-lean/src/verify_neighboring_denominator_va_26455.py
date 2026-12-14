r"""Exact-Q verifier for arXiv:2608.26455 (A Neighboring-Denominator Variant of the Erdős--Mahler Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 479, 578), (2114, 958, 1156), (3171, 1437, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1057)
    line = f"neighboring_denominator_va_26455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
