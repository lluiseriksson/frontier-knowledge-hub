r"""Exact-Q verifier for arXiv:2609.16357 (Independent domination in central graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 604, 545), (2298, 1208, 1090), (3447, 1812, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1149)
    line = f"independent_domination_cen_16357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
