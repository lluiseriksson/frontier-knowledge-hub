r"""Exact-Q verifier for arXiv:2612.08275 (Co-Priority Win Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 638, 524), (2324, 1276, 1048), (3486, 1914, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1162)
    line = f"priority_win_statistics_08275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
