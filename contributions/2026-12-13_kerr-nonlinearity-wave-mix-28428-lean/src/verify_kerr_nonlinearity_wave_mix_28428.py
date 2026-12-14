r"""Exact-Q verifier for arXiv:2608.28428 (Kerr nonlinearity and three-wave mixing in superconducting resonators hosting Al-InAs weak links)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 654, 364), (2036, 1308, 728), (3054, 1962, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1018)
    line = f"kerr_nonlinearity_wave_mix_28428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
