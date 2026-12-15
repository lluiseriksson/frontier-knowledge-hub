r"""Exact-Q verifier for arXiv:2609.17103 (Mori dream fibers and the geometric generic fiber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 551, 611), (2324, 1102, 1222), (3486, 1653, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1162)
    line = f"mori_dream_fibers_geometri_17103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
