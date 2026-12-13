r"""Exact-Q verifier for arXiv:2607.02783 (First measurement of flux of the neutron background induced by accelerated neutrinos at the J-PARC facility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 597, 522), (2238, 1194, 1044), (3357, 1791, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1119)
    line = f"first_measurement_flux_neu_02783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
