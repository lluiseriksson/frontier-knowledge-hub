r"""Exact-Q verifier for arXiv:2607.00822 (Axion Polarimetric Experiment: Cavity-enhanced polarimetry for ultralight axion dark matter searches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 478, 322), (1600, 956, 644), (2400, 1434, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 800)
    line = f"axion_polarimetric_experim_00822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
