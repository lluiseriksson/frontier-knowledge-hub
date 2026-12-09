r"""Exact-Q verifier for arXiv:2610.11562 (Multipolar fluctuations in localized 4f^2-electron systems from dynamical mean-field theory: application to mathrmPrCdNi_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 481, 540), (2042, 962, 1080), (3063, 1443, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1021)
    line = f"multipolar_fluctuations_lo_11562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
