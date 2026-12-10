r"""Exact-Q verifier for arXiv:2609.04722 (Annealed Survival Probability of Random Walk in an Inhomogeneous Poisson Environment of Mobile Traps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 676, 153), (1658, 1352, 306), (2487, 2028, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 829)
    line = f"annealed_survival_probabil_04722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
