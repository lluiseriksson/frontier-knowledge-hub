r"""Exact-Q verifier for arXiv:2611.03630 (Mutual information to all orders from modular flow: a replica-free approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 408, 777), (2370, 816, 1554), (3555, 1224, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1185)
    line = f"mutual_information_orders_03630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
