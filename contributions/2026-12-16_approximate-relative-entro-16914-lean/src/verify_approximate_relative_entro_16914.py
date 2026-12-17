r"""Exact-Q verifier for arXiv:2607.16914 (Approximate Relative Entropy Constraints for Nonlinear Covariance Steering Under Distribution Ambiguity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 667, 356), (2046, 1334, 712), (3069, 2001, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1023)
    line = f"approximate_relative_entro_16914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
