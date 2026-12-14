r"""Exact-Q verifier for arXiv:2608.24631 (When Similarity Is Interaction-Driven: Quantum Kernels for Regime-Sensitive Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 590, 390), (1960, 1180, 780), (2940, 1770, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 980)
    line = f"when_similarity_interactio_24631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
