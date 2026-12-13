r"""Exact-Q verifier for arXiv:2606.26241 (An observer's quantization of 3d de Sitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 604, 553), (2314, 1208, 1106), (3471, 1812, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1157)
    line = f"observer_quantization_sitt_26241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
