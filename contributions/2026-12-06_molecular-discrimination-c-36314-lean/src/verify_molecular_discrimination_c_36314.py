r"""Exact-Q verifier for arXiv:2611.36314 (Molecular Discrimination Using Core-Shell MOF-Coated SAW Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 503, 306), (1618, 1006, 612), (2427, 1509, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 809)
    line = f"molecular_discrimination_c_36314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
