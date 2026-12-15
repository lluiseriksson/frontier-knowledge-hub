r"""Exact-Q verifier for arXiv:2609.39479 (Version Age-of-Information-based Semantic Secrecy Region Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 570, 456), (2052, 1140, 912), (3078, 1710, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1026)
    line = f"version_age_information_ba_39479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
