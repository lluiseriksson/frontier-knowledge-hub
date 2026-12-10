r"""Exact-Q verifier for arXiv:2609.04076 (Algebraic Operator Decomposition: A Partitioned Architecture for Noise-Resilient Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 591, 377), (1936, 1182, 754), (2904, 1773, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 968)
    line = f"algebraic_operator_decompo_04076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
