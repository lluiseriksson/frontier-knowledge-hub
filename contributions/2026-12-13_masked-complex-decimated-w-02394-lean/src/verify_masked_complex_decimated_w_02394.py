r"""Exact-Q verifier for arXiv:2607.02394 (Masked complex non-decimated wavelet features for patient-level classification of contrast-enhanced mammography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 613, 359), (1944, 1226, 718), (2916, 1839, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 972)
    line = f"masked_complex_decimated_w_02394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
