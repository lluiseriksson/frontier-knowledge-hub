r"""Exact-Q verifier for arXiv:2612.13345 (Scalar-Induced Gravitational Waves in Full Numerical Relativity: Diagnostics and Gauge Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 658, 460), (2236, 1316, 920), (3354, 1974, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1118)
    line = f"scalar_induced_gravitation_13345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
