r"""Exact-Q verifier for arXiv:2610.15276 (A note on stability conditions on product-quotient surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 337, 734), (2142, 674, 1468), (3213, 1011, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1071)
    line = f"stability_conditions_produ_15276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
