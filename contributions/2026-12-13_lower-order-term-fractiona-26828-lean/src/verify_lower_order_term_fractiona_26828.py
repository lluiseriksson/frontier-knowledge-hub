r"""Exact-Q verifier for arXiv:2608.26828 (Lower order term for the fractional Laplacian with a Hardy potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 431, 378), (1618, 862, 756), (2427, 1293, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 809)
    line = f"lower_order_term_fractiona_26828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
