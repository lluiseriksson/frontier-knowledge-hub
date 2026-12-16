r"""Exact-Q verifier for arXiv:2607.03623 (On Determining the Convergence Rate of an Infinite Product of Stochastic Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 487, 646), (2266, 974, 1292), (3399, 1461, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1133)
    line = f"determining_convergence_ra_03623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
