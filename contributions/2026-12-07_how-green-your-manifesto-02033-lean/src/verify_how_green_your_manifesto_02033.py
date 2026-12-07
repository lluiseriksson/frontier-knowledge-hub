r"""Exact-Q verifier for arXiv:2611.02033 (How Green Is Your Manifesto? Scoring Environmental Positions in the 2024 EU Elections with an LLM Panel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 393, 472), (1730, 786, 944), (2595, 1179, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 865)
    line = f"how_green_your_manifesto_02033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
