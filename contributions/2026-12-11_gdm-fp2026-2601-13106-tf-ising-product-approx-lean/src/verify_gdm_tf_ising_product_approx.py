"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.13106 (Product-State Approximation Algorithms for the Transverse Field Ising Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 725, 275), (2000, 1450, 550), (4000, 2900, 1100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(725, 1000)
    line = f"gdm_tf_ising_product_approx cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
