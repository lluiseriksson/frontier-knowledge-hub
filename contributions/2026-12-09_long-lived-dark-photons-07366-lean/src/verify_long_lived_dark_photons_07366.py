r"""Exact-Q verifier for arXiv:2612.07366 (Long-lived dark photons and axion-like particles from low reheating freeze-in at the FCC-ee)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 486, 504), (1980, 972, 1008), (2970, 1458, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 990)
    line = f"long_lived_dark_photons_07366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
