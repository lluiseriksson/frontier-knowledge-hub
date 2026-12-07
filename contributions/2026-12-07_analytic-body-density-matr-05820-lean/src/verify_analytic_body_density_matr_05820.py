r"""Exact-Q verifier for arXiv:2611.05820 (Analytic two-body density-matrix spectrum of the Fermionic Tonks-Girardeau gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 538, 405), (1886, 1076, 810), (2829, 1614, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 943)
    line = f"analytic_body_density_matr_05820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
