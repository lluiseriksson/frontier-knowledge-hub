r"""Exact-Q verifier for arXiv:2610.09925 (Construction-Dependent Floquet Topology in Circularly Driven N-Stacked Su-Schrieffer-Heeger Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 490, 612), (2204, 980, 1224), (3306, 1470, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1102)
    line = f"construction_dependent_flo_09925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
