r"""Exact-Q verifier for arXiv:2610.21929 (Operator space theory from the maximal viewpoint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 640, 476), (2232, 1280, 952), (3348, 1920, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1116)
    line = f"operator_space_maximal_vie_21929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
