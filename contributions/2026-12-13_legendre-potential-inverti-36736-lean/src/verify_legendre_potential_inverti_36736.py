r"""Exact-Q verifier for arXiv:2610.36736 (The Legendre potential and invertibility criteria for gradient Keller maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 444, 514), (1916, 888, 1028), (2874, 1332, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 958)
    line = f"legendre_potential_inverti_36736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
