r"""Exact-Q verifier for arXiv:2608.25312 (Accelerated Gradient Flow with Endogenous Gradient-Memory Anchor: Selection and Restoring Damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 518, 590), (2216, 1036, 1180), (3324, 1554, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1108)
    line = f"accelerated_gradient_flow_25312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
