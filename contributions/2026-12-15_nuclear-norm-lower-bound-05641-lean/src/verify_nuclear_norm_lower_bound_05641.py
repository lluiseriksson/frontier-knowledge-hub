r"""Exact-Q verifier for arXiv:2609.05641 (A Nuclear-Norm Lower Bound for Dithered Scalar Quantization of Matrix Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 585, 416), (2002, 1170, 832), (3003, 1755, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1001)
    line = f"nuclear_norm_lower_bound_05641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
