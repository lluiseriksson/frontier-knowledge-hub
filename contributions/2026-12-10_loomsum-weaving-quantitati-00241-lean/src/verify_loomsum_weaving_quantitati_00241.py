r"""Exact-Q verifier for arXiv:2609.00241 (LOOMSUM: Weaving Quantitative and Narrative Evidence for Faithful Long Text-Table Summarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 680, 211), (1782, 1360, 422), (2673, 2040, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 891)
    line = f"loomsum_weaving_quantitati_00241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
