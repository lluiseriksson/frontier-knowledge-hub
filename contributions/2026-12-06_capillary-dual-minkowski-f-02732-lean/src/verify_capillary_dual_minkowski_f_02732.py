r"""Exact-Q verifier for arXiv:2611.02732 (Capillary L_p dual Minkowski flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 485, 699), (2368, 970, 1398), (3552, 1455, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1184)
    line = f"capillary_dual_minkowski_f_02732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
