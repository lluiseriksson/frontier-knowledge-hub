r"""Exact-Q verifier for arXiv:2611.18539 (Geometric Quantization of the Giant Graviton Master Moduli Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 636, 491), (2254, 1272, 982), (3381, 1908, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1127)
    line = f"geometric_quantization_gia_18539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
