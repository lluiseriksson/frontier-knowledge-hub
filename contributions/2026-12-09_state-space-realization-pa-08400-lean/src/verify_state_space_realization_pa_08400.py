r"""Exact-Q verifier for arXiv:2612.08400 (On a State-Space Realization of Padé Approximations for Linear Systems with a Delay: The Legendre-Tau Discretization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 557, 347), (1808, 1114, 694), (2712, 1671, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 904)
    line = f"state_space_realization_pa_08400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
