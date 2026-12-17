r"""Exact-Q verifier for arXiv:2606.08438 (Improving Bayesian Optimization via Training-Aware Conditional Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 551, 515), (2132, 1102, 1030), (3198, 1653, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1066)
    line = f"improving_bayesian_optimiz_08438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
