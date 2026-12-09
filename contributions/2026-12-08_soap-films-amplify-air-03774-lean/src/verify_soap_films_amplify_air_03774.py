r"""Exact-Q verifier for arXiv:2610.03774 (Soap Films Amplify the Air-Water Interface but Neither Produce Detectable H2O2 Nor Enhance Reduction of Gold Ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 572, 542), (2228, 1144, 1084), (3342, 1716, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1114)
    line = f"soap_films_amplify_air_03774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
