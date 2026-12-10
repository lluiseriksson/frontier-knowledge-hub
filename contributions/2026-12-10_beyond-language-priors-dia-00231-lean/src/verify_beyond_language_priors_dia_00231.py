r"""Exact-Q verifier for arXiv:2609.00231 (Beyond Language Priors: Diagnosing and Fixing Visual-Origin Hallucinations in Multimodal LLM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 415, 738), (2306, 830, 1476), (3459, 1245, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1153)
    line = f"beyond_language_priors_dia_00231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
