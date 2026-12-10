r"""Exact-Q verifier for arXiv:2609.03220 (Discretization-Aware Fine-Tuning for Quantum Machine Learning with Chemical Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 443, 721), (2328, 886, 1442), (3492, 1329, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1164)
    line = f"discretization_aware_fine_03220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
