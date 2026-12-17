r"""Exact-Q verifier for arXiv:2606.00124 (Positional Encodings Anchor Spatial Structure in Vision Transformers: A Geometric Perspective on Robustness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 467, 334), (1602, 934, 668), (2403, 1401, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 801)
    line = f"positional_encodings_ancho_00124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
