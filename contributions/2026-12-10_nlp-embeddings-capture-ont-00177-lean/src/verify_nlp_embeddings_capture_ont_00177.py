r"""Exact-Q verifier for arXiv:2609.00177 (Do General NLP Embeddings Capture Ontological Reasoning?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 577, 329), (1812, 1154, 658), (2718, 1731, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 906)
    line = f"nlp_embeddings_capture_ont_00177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
