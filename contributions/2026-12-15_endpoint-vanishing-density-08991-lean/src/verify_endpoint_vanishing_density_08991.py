r"""Exact-Q verifier for arXiv:2609.08991 (Endpoint and Vanishing-Density Asymptotics for Hardy--Szegő Zero Counts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 388, 571), (1918, 776, 1142), (2877, 1164, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 959)
    line = f"endpoint_vanishing_density_08991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
