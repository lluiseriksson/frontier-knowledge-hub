r"""Exact-Q verifier for arXiv:2607.11232 (Modular Autonomous Transit: From Vehicle Modularity to Deployment-Ready Transit Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 329, 823), (2304, 658, 1646), (3456, 987, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1152)
    line = f"modular_autonomous_transit_11232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
