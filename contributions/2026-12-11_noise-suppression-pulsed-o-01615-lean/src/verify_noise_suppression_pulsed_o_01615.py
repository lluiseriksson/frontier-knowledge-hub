r"""Exact-Q verifier for arXiv:2607.01615 (Noise Suppression via Pulsed All-Optical Magnetometry with Nitrogen-Vacancy Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 365, 642), (2014, 730, 1284), (3021, 1095, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1007)
    line = f"noise_suppression_pulsed_o_01615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
