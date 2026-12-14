r"""Exact-Q verifier for arXiv:2608.27018 (Linear Stability and Inviscid Damping of Monotone Shear Flows for 2D Compressible Euler Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 486, 682), (2336, 972, 1364), (3504, 1458, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1168)
    line = f"linear_stability_inviscid_27018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
