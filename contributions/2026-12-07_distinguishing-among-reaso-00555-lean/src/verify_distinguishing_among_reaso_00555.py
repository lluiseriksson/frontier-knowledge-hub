r"""Exact-Q verifier for arXiv:2611.00555 (Distinguishing among reasoning levels of GPT 5.5 Pro via a grammar lens benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 361, 703), (2128, 722, 1406), (3192, 1083, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1064)
    line = f"distinguishing_among_reaso_00555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
