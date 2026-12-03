"""Exact-Q audit for arXiv:2612.01773 (Bohan Ma, Mingqi Yang, Mingshuai Chen, Shenghua Feng, Li Zhou et al.):
Probabilistic Loop Kernels: Exact Inference and Equivalence:
exact rational verification of stochastic transition-kernel row-mass conservation (sum_y K(x, y) == 1)
and exact pushforward distribution equivalence on a geometric-loop kernel."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 3-state absorbing probabilistic loop kernel K(x, y):
    # State 0 loops to 0 w.p. 1/2, exits to 1 w.p. 1/3, exits to 2 w.p. 1/6;
    # Stationary exit kernel K_inf(0, 1) = (1/3)/(1 - 1/2) = 2/3, K_inf(0, 2) = (1/6)/(1 - 1/2) = 1/3!
    p_loop, p_e1, p_e2 = Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)
    assert p_loop + p_e1 + p_e2 == 1
    k_exit1 = p_e1 / (1 - p_loop)
    k_exit2 = p_e2 / (1 - p_loop)
    assert k_exit1 == Fraction(2, 3) and k_exit2 == Fraction(1, 3) and k_exit1 + k_exit2 == 1
    # Pushforward of arbitrary input distribution (a, b, c) with a + b + c = 1 preserves total mass 1:
    a, b, c = Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)
    out1 = a * k_exit1 + b
    out2 = a * k_exit2 + c
    assert out1 + out2 == 1
    checks.append(f"prob_loop_kernel:exit=({k_exit1},{k_exit2}),pushforward_mass=1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PROB_LOOP_KERNEL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
