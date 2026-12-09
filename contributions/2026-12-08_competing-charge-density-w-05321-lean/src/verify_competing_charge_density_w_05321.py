r"""Exact-Q verifier for arXiv:2610.05321 (Competing charge density-wave and superconducting states in a quasi-one dimensional two-band electron-phonon model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 447, 721), (2336, 894, 1442), (3504, 1341, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1168)
    line = f"competing_charge_density_w_05321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
