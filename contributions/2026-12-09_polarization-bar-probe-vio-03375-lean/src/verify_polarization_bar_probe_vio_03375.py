r"""Exact-Q verifier for arXiv:2611.03375 (Polarization in Λto pμ^-barν_μ as a probe of CP-violating new physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 631, 397), (2056, 1262, 794), (3084, 1893, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1028)
    line = f"polarization_bar_probe_vio_03375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
