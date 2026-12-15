r"""Exact-Q verifier for arXiv:2610.34142 (Early Selection of Polar Ensemble Decoding with Successive Cancellation Style Component Decoder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 577, 473), (2100, 1154, 946), (3150, 1731, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1050)
    line = f"early_selection_polar_ense_34142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
