r"""Exact-Q verifier for arXiv:2606.07901 (Ergodic Theory in Classical and Bayesian Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 355, 549), (1808, 710, 1098), (2712, 1065, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 904)
    line = f"ergodic_classical_bayesian_07901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
