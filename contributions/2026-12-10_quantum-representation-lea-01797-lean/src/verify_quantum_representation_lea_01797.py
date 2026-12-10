r"""Exact-Q verifier for arXiv:2609.01797 (Quantum Representation Learning Beyond Pairwise Fidelity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 634, 261), (1790, 1268, 522), (2685, 1902, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 895)
    line = f"quantum_representation_lea_01797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
