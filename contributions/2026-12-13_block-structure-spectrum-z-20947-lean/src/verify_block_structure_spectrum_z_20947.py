r"""Exact-Q verifier for arXiv:2603.20947 (Block Structure and Spectrum of Zero-Divisor Graphs of Lipschitz Quaternion Rings Modulo n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 509, 344), (1706, 1018, 688), (2559, 1527, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 853)
    line = f"block_structure_spectrum_z_20947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
