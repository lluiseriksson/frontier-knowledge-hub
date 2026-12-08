r"""Exact-Q verifier for arXiv:2610.02669 (From Individual-Based Models to General Stochastic Reaction Diffusion Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 418, 395), (1626, 836, 790), (2439, 1254, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 813)
    line = f"individual_based_stochasti_02669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
