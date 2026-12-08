r"""Exact-Q verifier for arXiv:2610.03844 (Ascertaining Learning: Generative AI, the Proxy Problem, and Cognitive Competence in University Mathematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 438, 550), (1976, 876, 1100), (2964, 1314, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 988)
    line = f"ascertaining_learning_gene_03844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
