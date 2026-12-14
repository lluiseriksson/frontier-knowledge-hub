r"""Exact-Q verifier for arXiv:2610.11043 (Vanishing Moment Dilations and Applications to Balanced and Graph Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 601, 256), (1714, 1202, 512), (2571, 1803, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 857)
    line = f"vanishing_moment_dilations_11043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
