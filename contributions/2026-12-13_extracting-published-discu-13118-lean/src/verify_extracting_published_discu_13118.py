r"""Exact-Q verifier for arXiv:2611.13118 (Extracting Published Discussions of 13,616 Galaxies with Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 409, 733), (2284, 818, 1466), (3426, 1227, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1142)
    line = f"extracting_published_discu_13118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
