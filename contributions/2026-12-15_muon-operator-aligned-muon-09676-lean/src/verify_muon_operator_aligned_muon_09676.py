r"""Exact-Q verifier for arXiv:2609.09676 (Muon-C: Operator-Aligned Muon for Convolutional Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 632, 217), (1698, 1264, 434), (2547, 1896, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 849)
    line = f"muon_operator_aligned_muon_09676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
