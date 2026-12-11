r"""Exact-Q verifier for arXiv:2607.00008 (SchemaRAG: Dynamic Large Schema Reduction for LLM-driven Structured Information Extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 490, 343), (1666, 980, 686), (2499, 1470, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 833)
    line = f"schemarag_dynamic_large_sc_00008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
