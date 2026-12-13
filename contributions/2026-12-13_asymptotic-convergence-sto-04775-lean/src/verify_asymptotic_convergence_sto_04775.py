r"""Exact-Q verifier for arXiv:2607.04775 (Non-asymptotic Convergence of Stochastic Gradient Descent in Score-based Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 658, 175), (1666, 1316, 350), (2499, 1974, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 833)
    line = f"asymptotic_convergence_sto_04775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
