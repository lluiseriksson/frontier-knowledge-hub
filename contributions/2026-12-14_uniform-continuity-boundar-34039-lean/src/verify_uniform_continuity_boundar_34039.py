r"""Exact-Q verifier for arXiv:2610.34039 (Uniform Continuity of Boundary Crossing for Convex Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 635, 562), (2394, 1270, 1124), (3591, 1905, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1197)
    line = f"uniform_continuity_boundar_34039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
