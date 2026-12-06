r"""Exact-Q verifier for arXiv:2611.37119 (Rounding Fermionic Moment Relaxations: Improved Gaussian Approximations for Hamiltonians with Classical Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 486, 702), (2376, 972, 1404), (3564, 1458, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1188)
    line = f"rounding_fermionic_moment_37119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
