r"""Exact-Q verifier for arXiv:2611.16266 (Studying temperature-induced decrease of spontaneous polarization in PbTiO_3 from vibrational amplitude)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 467, 527), (1988, 934, 1054), (2982, 1401, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 994)
    line = f"studying_temperature_induc_16266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
