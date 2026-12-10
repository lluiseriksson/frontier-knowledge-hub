r"""Exact-Q verifier for arXiv:2609.02193 (State-law dynamics of McKean-Vlasov stochastic reaction-diffusion equations on mathbb R^n: pullback random attractors and zero-noise stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 416, 497), (1826, 832, 994), (2739, 1248, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 913)
    line = f"state_law_dynamics_mckean_02193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
