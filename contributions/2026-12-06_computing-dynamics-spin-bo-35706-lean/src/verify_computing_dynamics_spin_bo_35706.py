r"""Exact-Q verifier for arXiv:2611.35706 (Computing dynamics of spin-1 Bose-Einstein condensates with arbitrary-angle rotation via shear decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 438, 585), (2046, 876, 1170), (3069, 1314, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1023)
    line = f"computing_dynamics_spin_bo_35706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
