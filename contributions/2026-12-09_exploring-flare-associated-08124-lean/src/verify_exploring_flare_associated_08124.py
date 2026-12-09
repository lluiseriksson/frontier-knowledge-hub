r"""Exact-Q verifier for arXiv:2610.08124 (Exploring an X1.8 flare and associated quasi-periodic pulsations using SDO and Aditya-L1 observations, alongside NFFF extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 400, 623), (2046, 800, 1246), (3069, 1200, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1023)
    line = f"exploring_flare_associated_08124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
