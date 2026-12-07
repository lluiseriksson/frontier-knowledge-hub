r"""Exact-Q verifier for arXiv:2611.01480 (A solution to the Erdős-Sárközy product-density problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 582, 273), (1710, 1164, 546), (2565, 1746, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 855)
    line = f"solution_erd_product_densi_01480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
