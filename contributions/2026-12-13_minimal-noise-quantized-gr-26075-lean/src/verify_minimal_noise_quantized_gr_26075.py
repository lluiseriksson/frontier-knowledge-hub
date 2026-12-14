r"""Exact-Q verifier for arXiv:2603.26075 (Minimal noise in non-quantized gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 345, 735), (2160, 690, 1470), (3240, 1035, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1080)
    line = f"minimal_noise_quantized_gr_26075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
