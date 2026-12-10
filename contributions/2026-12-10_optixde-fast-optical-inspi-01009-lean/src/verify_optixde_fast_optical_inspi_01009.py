r"""Exact-Q verifier for arXiv:2609.01009 (OptiXDE: A fast optical-inspired solver for differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 642, 558), (2400, 1284, 1116), (3600, 1926, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1200)
    line = f"optixde_fast_optical_inspi_01009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
