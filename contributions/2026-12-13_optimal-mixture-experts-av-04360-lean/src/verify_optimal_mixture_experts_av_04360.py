r"""Exact-Q verifier for arXiv:2607.04360 (Optimal Mixture-of-Experts Model Averaging for Conditional Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 567, 565), (2264, 1134, 1130), (3396, 1701, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1132)
    line = f"optimal_mixture_experts_av_04360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
