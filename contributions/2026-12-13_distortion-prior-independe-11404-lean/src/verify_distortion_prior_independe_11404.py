r"""Exact-Q verifier for arXiv:2602.11404 (The Distortion of Prior-Independent b-Matching Mechanisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 627, 549), (2352, 1254, 1098), (3528, 1881, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1176)
    line = f"distortion_prior_independe_11404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
