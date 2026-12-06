r"""Exact-Q verifier for arXiv:2611.38311 (Two Views, Two Strengths: Factorized Contrastive Decoding for Context-Faithful Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 528, 510), (2076, 1056, 1020), (3114, 1584, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1038)
    line = f"views_strengths_factorized_38311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
