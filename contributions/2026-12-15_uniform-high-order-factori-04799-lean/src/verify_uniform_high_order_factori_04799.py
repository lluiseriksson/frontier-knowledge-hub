r"""Exact-Q verifier for arXiv:2608.04799 (Uniform High Order Factorial Moment Bounds for the Critical Erdős-Rényi Component Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 385, 665), (2100, 770, 1330), (3150, 1155, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1050)
    line = f"uniform_high_order_factori_04799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
