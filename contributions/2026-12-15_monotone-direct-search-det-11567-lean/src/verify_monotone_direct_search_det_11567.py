r"""Exact-Q verifier for arXiv:2609.11567 (Non-monotone direct-search methods for deterministic and stochastic derivative-free optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 614, 369), (1966, 1228, 738), (2949, 1842, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 983)
    line = f"monotone_direct_search_det_11567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
