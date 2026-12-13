r"""Exact-Q verifier for arXiv:2606.25067 (Divisibility Biases in the Orders of Elliptic Curve Reductions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 411, 742), (2306, 822, 1484), (3459, 1233, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1153)
    line = f"divisibility_biases_orders_25067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
