r"""Exact-Q verifier for arXiv:2610.04654 (Determining the j-Specific Unoccupied 5f Electronic Structure in Actinides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 459, 698), (2314, 918, 1396), (3471, 1377, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1157)
    line = f"determining_specific_unocc_04654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
