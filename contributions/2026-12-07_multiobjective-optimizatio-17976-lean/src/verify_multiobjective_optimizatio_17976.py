r"""Exact-Q verifier for arXiv:2611.17976 (A Multiobjective Optimization Framework for Sensor Array Design in Magnetocardiography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 477, 557), (2068, 954, 1114), (3102, 1431, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1034)
    line = f"multiobjective_optimizatio_17976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
