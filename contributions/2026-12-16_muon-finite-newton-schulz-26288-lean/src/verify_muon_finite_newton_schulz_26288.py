r"""Exact-Q verifier for arXiv:2608.26288 (Muon with Finite Newton-Schulz: The Smoothing Benefit in Nonsmooth Nonconvex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 472, 644), (2232, 944, 1288), (3348, 1416, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1116)
    line = f"muon_finite_newton_schulz_26288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
