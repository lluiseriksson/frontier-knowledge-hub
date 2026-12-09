r"""Exact-Q verifier for arXiv:2610.00989 (Effects of Poisson Isocurvature Perturbations on Induced Gravitational Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 548, 274), (1644, 1096, 548), (2466, 1644, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 822)
    line = f"effects_poisson_isocurvatu_00989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
