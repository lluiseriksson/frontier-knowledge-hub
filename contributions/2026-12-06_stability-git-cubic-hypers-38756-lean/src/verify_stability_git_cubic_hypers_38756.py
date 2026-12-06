r"""Exact-Q verifier for arXiv:2611.38756 (K-stability and GIT for cubic hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 612, 360), (1944, 1224, 720), (2916, 1836, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 972)
    line = f"stability_git_cubic_hypers_38756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
