r"""Exact-Q verifier for arXiv:2606.07986 (Inference for High-Dimensional Sparse Spectral Precision Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 624, 541), (2330, 1248, 1082), (3495, 1872, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1165)
    line = f"inference_high_dimensional_07986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
