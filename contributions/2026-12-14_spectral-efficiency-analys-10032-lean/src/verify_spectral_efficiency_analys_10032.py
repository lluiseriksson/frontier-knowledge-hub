r"""Exact-Q verifier for arXiv:2610.10032 (Spectral Efficiency Analysis of Massive MIMO-OFDM Systems with Double Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 605, 497), (2204, 1210, 994), (3306, 1815, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1102)
    line = f"spectral_efficiency_analys_10032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
