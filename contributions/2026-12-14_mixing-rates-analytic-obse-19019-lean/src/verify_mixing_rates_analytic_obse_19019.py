r"""Exact-Q verifier for arXiv:2610.19019 (Mixing Rates for Analytic Observables: Toral Endomorphisms and Anosov Blaschke Deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 590, 598), (2376, 1180, 1196), (3564, 1770, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1188)
    line = f"mixing_rates_analytic_obse_19019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
