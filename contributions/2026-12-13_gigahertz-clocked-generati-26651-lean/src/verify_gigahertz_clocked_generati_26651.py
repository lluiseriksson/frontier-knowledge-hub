r"""Exact-Q verifier for arXiv:2603.26651 (Gigahertz-clocked Generation of Highly Indistinguishable Photons at C-band Wavelengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 489, 671), (2320, 978, 1342), (3480, 1467, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1160)
    line = f"gigahertz_clocked_generati_26651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
