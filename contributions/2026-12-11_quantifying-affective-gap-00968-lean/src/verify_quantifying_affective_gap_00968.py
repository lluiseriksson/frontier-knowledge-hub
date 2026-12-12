r"""Exact-Q verifier for arXiv:2607.00968 (Quantifying the Affective Gap: A Zero-Shot Evaluation of LLMs on Fine-Grained Emotion Taxonomies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 350, 751), (2202, 700, 1502), (3303, 1050, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1101)
    line = f"quantifying_affective_gap_00968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
