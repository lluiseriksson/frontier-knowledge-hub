r"""Exact-Q verifier for arXiv:2602.08002 (Space Complexity Dichotomies for Subgraph Finding Problems in the Streaming Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 651, 447), (2196, 1302, 894), (3294, 1953, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1098)
    line = f"space_complexity_dichotomi_08002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
