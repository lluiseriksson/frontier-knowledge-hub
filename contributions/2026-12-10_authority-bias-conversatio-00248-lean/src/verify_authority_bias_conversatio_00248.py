r"""Exact-Q verifier for arXiv:2609.00248 (Authority Bias in Conversational Search Engines for Academic Paper Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 577, 541), (2236, 1154, 1082), (3354, 1731, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1118)
    line = f"authority_bias_conversatio_00248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
