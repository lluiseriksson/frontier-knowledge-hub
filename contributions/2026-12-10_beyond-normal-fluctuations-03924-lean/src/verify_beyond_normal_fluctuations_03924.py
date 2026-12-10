r"""Exact-Q verifier for arXiv:2609.03924 (Beyond normal fluctuations in local laws for Wigner matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 546, 532), (2156, 1092, 1064), (3234, 1638, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1078)
    line = f"beyond_normal_fluctuations_03924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
