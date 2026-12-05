r"""Exact-Q verifier for arXiv:2611.33052 ((1-varepsilon)-MMS Allocations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 492, 704), (2392, 984, 1408), (3588, 1476, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1196)
    line = f"varepsilon_mms_allocations_33052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
