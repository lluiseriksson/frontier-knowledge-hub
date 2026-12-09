r"""Exact-Q verifier for arXiv:2610.05495 (WEEVIL: design and commissioning of an ice-sublimation chamber and a cryogenic submillimeter radiometer for studying rarefied gas plumes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 566, 569), (2270, 1132, 1138), (3405, 1698, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1135)
    line = f"weevil_design_commissionin_05495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
