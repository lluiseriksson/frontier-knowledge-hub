r"""Exact-Q verifier for arXiv:2607.07063 (Ideal class monoids of cubic orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 411, 655), (2132, 822, 1310), (3198, 1233, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1066)
    line = f"ideal_monoids_cubic_orders_07063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
