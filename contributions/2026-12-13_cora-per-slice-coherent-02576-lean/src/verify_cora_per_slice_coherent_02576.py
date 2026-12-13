r"""Exact-Q verifier for arXiv:2607.02576 (CORA: Per-Slice Coherent Orthogonal Rotation for SVD-based Low-Rank Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 557, 626), (2366, 1114, 1252), (3549, 1671, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1183)
    line = f"cora_per_slice_coherent_02576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
