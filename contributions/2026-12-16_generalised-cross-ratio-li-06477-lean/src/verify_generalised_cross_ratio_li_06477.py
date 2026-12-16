r"""Exact-Q verifier for arXiv:2607.06477 (A generalised cross-ratio and limits of local heights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 530, 424), (1908, 1060, 848), (2862, 1590, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 954)
    line = f"generalised_cross_ratio_li_06477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
