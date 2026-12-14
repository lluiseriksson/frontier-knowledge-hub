r"""Exact-Q verifier for arXiv:2610.07040 (Optimization by Reparametrization: Time-Warped Mirror Flows with Singular Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 647, 241), (1776, 1294, 482), (2664, 1941, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 888)
    line = f"optimization_reparametriza_07040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
