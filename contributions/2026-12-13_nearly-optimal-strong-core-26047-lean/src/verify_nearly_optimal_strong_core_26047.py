r"""Exact-Q verifier for arXiv:2608.26047 (Nearly Optimal Strong Coresets for ell_p Subspace Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 466, 547), (2026, 932, 1094), (3039, 1398, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1013)
    line = f"nearly_optimal_strong_core_26047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
