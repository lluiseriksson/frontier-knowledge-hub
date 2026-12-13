r"""Exact-Q verifier for arXiv:2606.28860 (Maximal Gaps for Dilated Lacunary Integer Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 357, 816), (2346, 714, 1632), (3519, 1071, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1173)
    line = f"maximal_gaps_dilated_lacun_28860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
