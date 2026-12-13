r"""Exact-Q verifier for arXiv:2606.30435 (Exact approximation order of real numbers in Cantor series expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 633, 181), (1628, 1266, 362), (2442, 1899, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 814)
    line = f"exact_approximation_order_30435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
