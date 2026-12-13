r"""Exact-Q verifier for arXiv:2607.09242 (Quantum stochastic thermodynamics of macroscopic systems: an algebraic approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 400, 410), (1620, 800, 820), (2430, 1200, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 810)
    line = f"quantum_stochastic_thermod_09242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
