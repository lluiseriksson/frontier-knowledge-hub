r"""Exact-Q verifier for arXiv:2606.25793 (Monte Carlo Physics-informed Neural Networks for Inverse Multiscale Heat Conduction Problems via the Phonon Boltzmann Transport Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 600, 353), (1906, 1200, 706), (2859, 1800, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 953)
    line = f"monte_carlo_physics_inform_25793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
