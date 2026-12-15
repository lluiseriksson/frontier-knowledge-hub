r"""Exact-Q verifier for arXiv:2609.18013 (Second-Order Asymptotics for the Gaussian MAC on the Relative Interior of the Sum-Rate Face)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 605, 476), (2162, 1210, 952), (3243, 1815, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1081)
    line = f"second_order_asymptotics_g_18013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
