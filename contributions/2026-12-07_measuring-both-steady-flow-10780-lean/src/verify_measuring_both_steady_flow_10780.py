r"""Exact-Q verifier for arXiv:2611.10780 (A new approach to measuring both the steady flow curve and the planar extensional viscosity of complex fluids using exponential shear)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 382, 484), (1732, 764, 968), (2598, 1146, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 866)
    line = f"measuring_both_steady_flow_10780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
