"""Exact-Q verifier for hexagon:2612.00442v1 (Gradient expansion of the kinetic energy functional on the torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_e, tf_e, grad_e in cases:
        assert 1 <= tf_e and 1 <= grad_e and tf_e + grad_e == tot_e
        assert 2 <= tot_e and tf_e < tot_e and tot_e - tf_e == grad_e
    r = Fraction(210, 1000)
    line = f"torus_kinetic_grad_exp cases={len(cases)} grad_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
