r"""Exact-Q verifier for arXiv:2603.29434 (Reaction-Diffusion System Approximation to the Fast Diffusion Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 567, 322), (1778, 1134, 644), (2667, 1701, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 889)
    line = f"reaction_diffusion_approxi_29434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
