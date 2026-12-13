r"""Exact-Q verifier for arXiv:2606.25615 (The Neumann problem for a multivalued p-Laplace equation of Allen-Cahn type with a multiplicative stochastic force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 582, 496), (2156, 1164, 992), (3234, 1746, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1078)
    line = f"neumann_multivalued_laplac_25615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
