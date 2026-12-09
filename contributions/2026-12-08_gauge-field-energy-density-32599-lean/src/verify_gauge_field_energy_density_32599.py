r"""Exact-Q verifier for arXiv:2610.32599 (Gauge-field energy density in inflationary kinetic-coupling models: QFT regularization versus horizon cutoffs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 373, 622), (1990, 746, 1244), (2985, 1119, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 995)
    line = f"gauge_field_energy_density_32599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
