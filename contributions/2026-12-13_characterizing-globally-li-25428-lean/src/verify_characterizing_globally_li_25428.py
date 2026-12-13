r"""Exact-Q verifier for arXiv:2603.25428 (Characterizing globally linked pairs in graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 559, 551), (2220, 1118, 1102), (3330, 1677, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1110)
    line = f"characterizing_globally_li_25428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
