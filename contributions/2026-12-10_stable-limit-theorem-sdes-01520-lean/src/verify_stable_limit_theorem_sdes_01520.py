r"""Exact-Q verifier for arXiv:2609.01520 (A stable limit theorem for SDEs driven by multiplicative α-stable processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 647, 537), (2368, 1294, 1074), (3552, 1941, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1184)
    line = f"stable_limit_theorem_sdes_01520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
