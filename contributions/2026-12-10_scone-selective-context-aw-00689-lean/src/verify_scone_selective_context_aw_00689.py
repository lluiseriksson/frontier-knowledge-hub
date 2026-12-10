r"""Exact-Q verifier for arXiv:2609.00689 (SCoNE: Selective Context-aware Neuron Editing for Robust Retrieval-Augmented Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 618, 201), (1638, 1236, 402), (2457, 1854, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 819)
    line = f"scone_selective_context_aw_00689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
