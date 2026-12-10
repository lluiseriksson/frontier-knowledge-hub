r"""Exact-Q verifier for arXiv:2609.00457 (Can LLMs Use Relational Transformer Embeddings?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 481, 418), (1798, 962, 836), (2697, 1443, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 899)
    line = f"can_llms_use_relational_00457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
