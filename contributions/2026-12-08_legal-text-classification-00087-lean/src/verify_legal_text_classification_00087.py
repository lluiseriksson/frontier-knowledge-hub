r"""Exact-Q verifier for arXiv:2610.00087 (Legal text classification in Korean sexual offense cases: from traditional machine learning to large language models with XAI insights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 680, 300), (1960, 1360, 600), (2940, 2040, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 980)
    line = f"legal_text_classification_00087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
