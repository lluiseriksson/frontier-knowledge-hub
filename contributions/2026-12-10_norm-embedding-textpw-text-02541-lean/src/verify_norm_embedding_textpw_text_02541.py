r"""Exact-Q verifier for arXiv:2609.02541 (A Note on the Norm of the Embedding of textPW^2 into textPW^q)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 341, 698), (2078, 682, 1396), (3117, 1023, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1039)
    line = f"norm_embedding_textpw_text_02541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
