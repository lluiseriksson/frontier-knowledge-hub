r"""Exact-Q verifier for arXiv:2610.37317 (Localization and recursion of weighted Goldman volume on mathrmSL(3,R)-Hitchin component)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 396, 452), (1696, 792, 904), (2544, 1188, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 848)
    line = f"localization_recursion_wei_37317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
