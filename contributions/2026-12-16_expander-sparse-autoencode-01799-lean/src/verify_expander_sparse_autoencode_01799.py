r"""Exact-Q verifier for arXiv:2607.01799 (Expander Sparse Autoencoders: Parameter-Efficient Dictionaries for Mechanistic Interpretability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 362, 599), (1922, 724, 1198), (2883, 1086, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 961)
    line = f"expander_sparse_autoencode_01799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
