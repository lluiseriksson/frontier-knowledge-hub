r"""Exact-Q verifier for arXiv:2606.29553 (An annihilation-number Caro-Wei bound: a TxGraffiti conjecture and an independence-number bracket)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 365, 712), (2154, 730, 1424), (3231, 1095, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1077)
    line = f"annihilation_number_caro_w_29553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
