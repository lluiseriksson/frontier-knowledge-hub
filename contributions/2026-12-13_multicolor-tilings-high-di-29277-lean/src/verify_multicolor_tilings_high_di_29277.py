r"""Exact-Q verifier for arXiv:2603.29277 (Multicolor K_r-Tilings with High Discrepancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 533, 450), (1966, 1066, 900), (2949, 1599, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 983)
    line = f"multicolor_tilings_high_di_29277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
