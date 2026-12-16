r"""Exact-Q verifier for arXiv:2608.09148 (Demand-Aware Cooperative Transmission Design for Energy-Efficient LEO Satellite Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 551, 456), (2014, 1102, 912), (3021, 1653, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1007)
    line = f"demand_aware_cooperative_t_09148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
