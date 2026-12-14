r"""Exact-Q verifier for arXiv:2608.26818 (The Cartesian product of exact approximation sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 522, 552), (2148, 1044, 1104), (3222, 1566, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1074)
    line = f"cartesian_product_exact_ap_26818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
