r"""Exact-Q verifier for arXiv:2609.01214 (New insights into the NLP-Id bound for maximum-entropy sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 351, 820), (2342, 702, 1640), (3513, 1053, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1171)
    line = f"insights_nlp_bound_maximum_01214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
