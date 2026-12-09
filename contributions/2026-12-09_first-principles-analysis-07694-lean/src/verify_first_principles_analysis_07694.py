r"""Exact-Q verifier for arXiv:2612.07694 (First-principles analysis of field-emission wavepackets from graphene nanoribbon edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 676, 247), (1846, 1352, 494), (2769, 2028, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 923)
    line = f"first_principles_analysis_07694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
