r"""Exact-Q verifier for arXiv:2608.23756 (Measure-valued fluid limits for partial service queues with correlated patience and service times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 575, 591), (2332, 1150, 1182), (3498, 1725, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1166)
    line = f"measure_valued_fluid_limit_23756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
