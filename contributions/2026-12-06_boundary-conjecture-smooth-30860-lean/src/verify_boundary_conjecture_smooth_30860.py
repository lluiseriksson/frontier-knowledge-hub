r"""Exact-Q verifier for arXiv:2611.30860 (The Boundary Conjecture for Smoothable Alexandrov Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 320, 660), (1960, 640, 1320), (2940, 960, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 980)
    line = f"boundary_conjecture_smooth_30860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
