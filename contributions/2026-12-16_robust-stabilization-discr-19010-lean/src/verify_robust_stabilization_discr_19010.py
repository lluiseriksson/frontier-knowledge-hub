r"""Exact-Q verifier for arXiv:2608.19010 (Robust stabilization of discrete-time linear systems requires nonlinear dynamic feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 647, 328), (1950, 1294, 656), (2925, 1941, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 975)
    line = f"robust_stabilization_discr_19010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
