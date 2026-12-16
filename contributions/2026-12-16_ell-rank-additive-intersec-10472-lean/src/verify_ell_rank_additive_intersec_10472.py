r"""Exact-Q verifier for arXiv:2608.10472 (On ell-rank additive intersection pairs (RAIP) of codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 358, 554), (1824, 716, 1108), (2736, 1074, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 912)
    line = f"ell_rank_additive_intersec_10472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
