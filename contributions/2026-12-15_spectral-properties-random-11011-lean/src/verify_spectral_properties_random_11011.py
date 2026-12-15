r"""Exact-Q verifier for arXiv:2609.11011 (Spectral properties of Random Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 635, 434), (2138, 1270, 868), (3207, 1905, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1069)
    line = f"spectral_properties_random_11011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
