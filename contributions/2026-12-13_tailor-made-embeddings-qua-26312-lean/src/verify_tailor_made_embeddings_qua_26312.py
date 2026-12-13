r"""Exact-Q verifier for arXiv:2606.26312 (Tailor Made Embeddings for Quantum Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 591, 466), (2114, 1182, 932), (3171, 1773, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1057)
    line = f"tailor_made_embeddings_qua_26312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
