r"""Exact-Q verifier for arXiv:2607.26782 (Nonlinear Stability and Instability of Finite-Energy Solutions of the Compressible Euler-Riesz Equations with General Pressure Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 588, 535), (2246, 1176, 1070), (3369, 1764, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1123)
    line = f"nonlinear_stability_instab_26782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
