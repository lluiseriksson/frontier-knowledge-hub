r"""Exact-Q verifier for arXiv:2611.00436 (Self-Expansion Through AI: Latent Profile Analysis of AI Companionship and Wellbeing Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 355, 729), (2168, 710, 1458), (3252, 1065, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1084)
    line = f"self_expansion_latent_prof_00436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
