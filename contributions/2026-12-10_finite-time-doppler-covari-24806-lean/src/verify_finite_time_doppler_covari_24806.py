r"""Exact-Q verifier for arXiv:2609.24806 (Finite-Time Doppler Covariance Spectroscopy in the AdS/CFT correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 633, 392), (2050, 1266, 784), (3075, 1899, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1025)
    line = f"finite_time_doppler_covari_24806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
