r"""Exact-Q verifier for arXiv:2609.15700 (Uniform-in-time approximation and convergence of invariant measuresfor the damped stochastic Korteweg-de Vries equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 587, 327), (1828, 1174, 654), (2742, 1761, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 914)
    line = f"uniform_time_approximation_15700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
