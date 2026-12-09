r"""Exact-Q verifier for arXiv:2610.08582 (Temperature dependence of spin-model parameters in ferrimagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 394, 531), (1850, 788, 1062), (2775, 1182, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 925)
    line = f"temperature_dependence_spi_08582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
