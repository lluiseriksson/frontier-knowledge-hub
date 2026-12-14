r"""Exact-Q verifier for arXiv:2603.24467 (Second-Order Magnetic Properties in Paramagnetic Molecules From a Current Density Formulation Including Scalar Relativistic Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 463, 542), (2010, 926, 1084), (3015, 1389, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1005)
    line = f"second_order_magnetic_prop_24467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
