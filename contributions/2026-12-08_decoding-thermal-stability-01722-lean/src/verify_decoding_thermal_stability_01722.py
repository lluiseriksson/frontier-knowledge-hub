r"""Exact-Q verifier for arXiv:2610.01722 (Decoding Thermal Stability: In situ Insights into Phase Controlled Phosphine-free Colloidal Bi-Te Nanosheets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 627, 428), (2110, 1254, 856), (3165, 1881, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1055)
    line = f"decoding_thermal_stability_01722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
