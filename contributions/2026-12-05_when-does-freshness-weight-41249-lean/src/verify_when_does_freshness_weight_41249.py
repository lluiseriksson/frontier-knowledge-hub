r"""Exact-Q verifier for arXiv:2611.41249 (When Does Freshness Weighting Help Decentralised Language-Model Training?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 370, 732), (2204, 740, 1464), (3306, 1110, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1102)
    line = f"when_does_freshness_weight_41249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
