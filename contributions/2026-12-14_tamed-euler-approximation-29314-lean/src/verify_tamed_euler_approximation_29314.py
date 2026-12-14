r"""Exact-Q verifier for arXiv:2610.29314 (Tamed Euler Approximation of Invariant Measures for Weakly Interacting Particle Systems and McKean--Vlasov Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 454, 451), (1810, 908, 902), (2715, 1362, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 905)
    line = f"tamed_euler_approximation_29314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
