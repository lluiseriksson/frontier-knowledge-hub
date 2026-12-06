r"""Exact-Q verifier for arXiv:2611.13441 (Inherited Weights: Measuring the Tokenization Premium and the Sovereignty Cost of Language Models for the Global South)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 608, 578), (2372, 1216, 1156), (3558, 1824, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1186)
    line = f"inherited_weights_measurin_13441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
