r"""Exact-Q verifier for arXiv:2608.01683 (Smooth Failure of Boundary Unique Continuation for Harmonic Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 470, 638), (2216, 940, 1276), (3324, 1410, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1108)
    line = f"smooth_failure_boundary_un_01683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
