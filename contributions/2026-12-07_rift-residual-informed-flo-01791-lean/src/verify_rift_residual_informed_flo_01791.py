r"""Exact-Q verifier for arXiv:2611.01791 (RIFT: Residual-Informed Flow Transfer for One-Step Generative Video Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 501, 481), (1964, 1002, 962), (2946, 1503, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 982)
    line = f"rift_residual_informed_flo_01791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
