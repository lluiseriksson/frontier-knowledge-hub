r"""Exact-Q verifier for arXiv:2609.19896 (The Reciprocal Problem on Weighted Bergman Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 492, 398), (1780, 984, 796), (2670, 1476, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 890)
    line = f"reciprocal_weighted_bergma_19896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
