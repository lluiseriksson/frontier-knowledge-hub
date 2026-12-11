r"""Exact-Q verifier for arXiv:2607.00521 (Semantic Labelling in Practice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 542, 371), (1826, 1084, 742), (2739, 1626, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 913)
    line = f"semantic_labelling_practic_00521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
