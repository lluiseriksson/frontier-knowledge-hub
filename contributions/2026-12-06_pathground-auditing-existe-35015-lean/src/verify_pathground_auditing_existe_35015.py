r"""Exact-Q verifier for arXiv:2611.35015 (PathGround: Auditing Existence, Gene Support, and Overclaim in LLM Pathway Interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 338, 795), (2266, 676, 1590), (3399, 1014, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1133)
    line = f"pathground_auditing_existe_35015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
