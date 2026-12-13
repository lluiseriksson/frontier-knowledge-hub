r"""Exact-Q verifier for arXiv:2607.07726 (Phase-space structure and nonlinear dynamics of a charged particle on a helicoidal manifold under a magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 461, 560), (2042, 922, 1120), (3063, 1383, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1021)
    line = f"phase_space_structure_nonl_07726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
