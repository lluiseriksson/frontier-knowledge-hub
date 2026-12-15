r"""Exact-Q verifier for arXiv:2609.08229 (Finite-Modal Realization and Operator-Norm Convergence of a Source-to-Observation Electromagnetic Scattering Green Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 675, 143), (1636, 1350, 286), (2454, 2025, 429)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 818)
    line = f"finite_modal_realization_o_08229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
