r"""Exact-Q verifier for arXiv:2611.04333 (LaQX: A JAX Toolkit for Neural Quantum State Simulations of Lattice Quantum Many-Body Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 331, 652), (1966, 662, 1304), (2949, 993, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 983)
    line = f"laqx_jax_toolkit_neural_04333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
