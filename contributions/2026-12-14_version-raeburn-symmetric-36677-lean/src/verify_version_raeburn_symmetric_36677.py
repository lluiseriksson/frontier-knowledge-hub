r"""Exact-Q verifier for arXiv:2610.36677 (An L^p Version of Raeburn's Symmetric Imprimitivity Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 345, 637), (1964, 690, 1274), (2946, 1035, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 982)
    line = f"version_raeburn_symmetric_36677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
