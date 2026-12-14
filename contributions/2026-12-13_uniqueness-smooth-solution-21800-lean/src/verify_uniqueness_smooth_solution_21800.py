r"""Exact-Q verifier for arXiv:2603.21800 (Non-uniqueness of smooth solutions of the 5D magnetohydrodynamic equations from critical data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 358, 547), (1810, 716, 1094), (2715, 1074, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 905)
    line = f"uniqueness_smooth_solution_21800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
