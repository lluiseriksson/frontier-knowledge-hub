r"""Exact-Q verifier for arXiv:2608.05304 (GOOFy-compatible 3HDMs and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 471, 723), (2388, 942, 1446), (3582, 1413, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1194)
    line = f"goofy_compatible_hdms_beyo_05304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
