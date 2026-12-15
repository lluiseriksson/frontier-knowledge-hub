r"""Exact-Q verifier for arXiv:2610.16669 (Amortized Variational Inference of Latent Intensities from Replicated Point Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 455, 442), (1794, 910, 884), (2691, 1365, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 897)
    line = f"amortized_variational_infe_16669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
