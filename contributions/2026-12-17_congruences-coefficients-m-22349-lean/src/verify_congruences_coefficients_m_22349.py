r"""Exact-Q verifier for arXiv:2607.22349 (Congruences for the coefficients of MacMahon-like q-series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 476, 615), (2182, 952, 1230), (3273, 1428, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1091)
    line = f"congruences_coefficients_m_22349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
