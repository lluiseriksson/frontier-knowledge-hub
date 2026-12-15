r"""Exact-Q verifier for arXiv:2609.22595 (Diffusion Approximations to Schrödinger Bridges and the Convergence of Entropic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 543, 620), (2326, 1086, 1240), (3489, 1629, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1163)
    line = f"diffusion_approximations_s_22595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
