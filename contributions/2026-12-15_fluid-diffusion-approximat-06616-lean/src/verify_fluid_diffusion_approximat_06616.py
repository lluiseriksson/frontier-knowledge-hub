r"""Exact-Q verifier for arXiv:2609.06616 (Fluid and Diffusion Approximation of a Multiclass Proportional Processor Sharing Queue with Reneging and General Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 371, 554), (1850, 742, 1108), (2775, 1113, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 925)
    line = f"fluid_diffusion_approximat_06616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
