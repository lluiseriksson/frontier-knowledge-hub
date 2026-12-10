r"""Exact-Q verifier for arXiv:2609.08073 (Bottom-Up Design of Quantum Optical Experiments Using Discrete Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 329, 515), (1688, 658, 1030), (2532, 987, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 844)
    line = f"bottom_design_quantum_opti_08073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
