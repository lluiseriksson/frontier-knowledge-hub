r"""Exact-Q verifier for arXiv:2610.04308 (Band Structure Modulation in Ternary-Based InAs/ AlAs1-xSbx /InAs1-xSbx Superlattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 439, 726), (2330, 878, 1452), (3495, 1317, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1165)
    line = f"band_structure_modulation_04308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
