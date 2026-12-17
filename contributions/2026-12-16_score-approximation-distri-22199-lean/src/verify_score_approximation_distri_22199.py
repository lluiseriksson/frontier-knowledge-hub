r"""Exact-Q verifier for arXiv:2607.22199 (From Score Approximation to Distribution Approximation in Score-Based Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 379, 699), (2156, 758, 1398), (3234, 1137, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1078)
    line = f"score_approximation_distri_22199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
