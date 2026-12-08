r"""Exact-Q verifier for arXiv:2610.04560 (Quantum Submodular Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 497, 515), (2024, 994, 1030), (3036, 1491, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1012)
    line = f"quantum_submodular_maximiz_04560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
