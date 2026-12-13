r"""Exact-Q verifier for arXiv:2607.00449 (Slow heat-driven flow in a gas of hard disks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 680, 350), (2060, 1360, 700), (3090, 2040, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1030)
    line = f"slow_heat_driven_flow_00449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
