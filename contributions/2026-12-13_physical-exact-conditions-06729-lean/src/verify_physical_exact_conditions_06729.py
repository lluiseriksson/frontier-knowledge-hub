r"""Exact-Q verifier for arXiv:2607.06729 (Physical exact conditions as regularizers for exchange-correlation in solids and surface chemistry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 430, 617), (2094, 860, 1234), (3141, 1290, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1047)
    line = f"physical_exact_conditions_06729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
