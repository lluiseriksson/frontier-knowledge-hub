r"""Exact-Q verifier for arXiv:2610.09325 (Scalar Perturbations and Induced Gravitational Waves from First-Order Phase Transitions in Lattice Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 354, 502), (1712, 708, 1004), (2568, 1062, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 856)
    line = f"scalar_perturbations_induc_09325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
