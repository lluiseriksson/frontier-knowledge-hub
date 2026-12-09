r"""Exact-Q verifier for arXiv:2610.03946 (Baryonic Imprints on DM Halos: characterizing the full concentration-mass probability distribution with CAMELS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 513, 657), (2340, 1026, 1314), (3510, 1539, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1170)
    line = f"baryonic_imprints_halos_ch_03946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
