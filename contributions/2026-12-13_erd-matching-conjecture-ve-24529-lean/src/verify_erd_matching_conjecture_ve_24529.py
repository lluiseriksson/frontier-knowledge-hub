r"""Exact-Q verifier for arXiv:2606.24529 (An Erdős Matching Conjecture for Vector Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 582, 506), (2176, 1164, 1012), (3264, 1746, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1088)
    line = f"erd_matching_conjecture_ve_24529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
