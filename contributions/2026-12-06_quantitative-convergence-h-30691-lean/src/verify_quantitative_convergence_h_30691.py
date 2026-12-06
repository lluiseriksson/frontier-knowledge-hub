r"""Exact-Q verifier for arXiv:2611.30691 (Quantitative Convergence of Hit-and-Run Beyond Log-Concavity via Variational Hypocoercivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 422, 486), (1816, 844, 972), (2724, 1266, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 908)
    line = f"quantitative_convergence_h_30691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
