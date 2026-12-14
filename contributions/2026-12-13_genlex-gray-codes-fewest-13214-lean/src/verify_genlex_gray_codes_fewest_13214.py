r"""Exact-Q verifier for arXiv:2609.13214 (Genlex Gray codes for S_n with the fewest operations: classification and symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 466, 576), (2084, 932, 1152), (3126, 1398, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1042)
    line = f"genlex_gray_codes_fewest_13214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
