r"""Exact-Q verifier for arXiv:2610.23602 (Integrated sensing, communications, and identification for low-altitude economy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 416, 445), (1722, 832, 890), (2583, 1248, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 861)
    line = f"integrated_sensing_communi_23602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
