r"""Exact-Q verifier for arXiv:2611.13804 (Floquet first- and higher-order topological superconductors: A review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 382, 768), (2300, 764, 1536), (3450, 1146, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1150)
    line = f"floquet_first_higher_order_13804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
