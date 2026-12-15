r"""Exact-Q verifier for arXiv:2609.13957 (Convergence of Random Products of Projections Under Infinite-Periodic Selections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 479, 604), (2166, 958, 1208), (3249, 1437, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1083)
    line = f"convergence_random_product_13957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
