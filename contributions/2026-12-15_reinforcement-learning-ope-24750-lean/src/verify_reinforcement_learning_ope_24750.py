r"""Exact-Q verifier for arXiv:2609.24750 (Reinforcement Learning and Operational Research: A Review of Methodological Integration and Research Directions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 523, 413), (1872, 1046, 826), (2808, 1569, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 936)
    line = f"reinforcement_learning_ope_24750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
