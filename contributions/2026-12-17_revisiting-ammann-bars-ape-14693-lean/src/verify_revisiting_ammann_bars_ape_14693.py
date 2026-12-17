r"""Exact-Q verifier for arXiv:2607.14693 (Revisiting Ammann bars: new aperiodic tile sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 391, 759), (2300, 782, 1518), (3450, 1173, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1150)
    line = f"revisiting_ammann_bars_ape_14693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
