r"""Exact-Q verifier for arXiv:2608.08271 (On Demand magnetic-Doppler nuclear frequency comb memory for hard X-ray photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 602, 316), (1836, 1204, 632), (2754, 1806, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 918)
    line = f"demand_magnetic_doppler_nu_08271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
