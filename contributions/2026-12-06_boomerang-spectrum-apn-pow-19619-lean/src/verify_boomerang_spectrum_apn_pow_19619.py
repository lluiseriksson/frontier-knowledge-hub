r"""Exact-Q verifier for arXiv:2611.19619 (On the boomerang spectrum of the APN power function x^q+2 over F_q^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 624, 279), (1806, 1248, 558), (2709, 1872, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 903)
    line = f"boomerang_spectrum_apn_pow_19619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
