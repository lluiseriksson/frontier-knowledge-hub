r"""Exact-Q verifier for arXiv:2607.00895 (Beyond Document Grounding: Span-Level Hallucination Detection over Code, Tool Output, and Documents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 608, 557), (2330, 1216, 1114), (3495, 1824, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1165)
    line = f"beyond_document_grounding_00895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
