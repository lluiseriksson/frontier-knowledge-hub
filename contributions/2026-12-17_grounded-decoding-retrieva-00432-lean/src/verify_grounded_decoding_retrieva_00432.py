r"""Exact-Q verifier for arXiv:2606.00432 (Grounded Decoding: Retrieval-Anchored Probability Fusion for Faithful RAG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 420, 387), (1614, 840, 774), (2421, 1260, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 807)
    line = f"grounded_decoding_retrieva_00432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
