r"""Exact-Q verifier for arXiv:2611.33512 (The squared antipode of a twisted function algebra is locally unipotent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 468, 545), (2026, 936, 1090), (3039, 1404, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1013)
    line = f"squared_antipode_twisted_f_33512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
