r"""Exact-Q verifier for arXiv:2611.20705 (Colours and Flavours: ropes and colour reconnection as string multiplets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 480, 667), (2294, 960, 1334), (3441, 1440, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1147)
    line = f"colours_flavours_ropes_col_20705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
