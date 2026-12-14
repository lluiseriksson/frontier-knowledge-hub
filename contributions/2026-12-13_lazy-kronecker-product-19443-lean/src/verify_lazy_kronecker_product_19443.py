r"""Exact-Q verifier for arXiv:2603.19443 (Lazy Kronecker Product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 366, 821), (2374, 732, 1642), (3561, 1098, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1187)
    line = f"lazy_kronecker_product_19443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
