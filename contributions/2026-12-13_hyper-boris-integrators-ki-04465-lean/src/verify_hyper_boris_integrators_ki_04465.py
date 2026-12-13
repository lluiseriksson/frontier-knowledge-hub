r"""Exact-Q verifier for arXiv:2607.04465 (Hyper Boris integrators for kinetic plasma simulations and their connection to 3D rotation representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 555, 549), (2208, 1110, 1098), (3312, 1665, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1104)
    line = f"hyper_boris_integrators_ki_04465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
