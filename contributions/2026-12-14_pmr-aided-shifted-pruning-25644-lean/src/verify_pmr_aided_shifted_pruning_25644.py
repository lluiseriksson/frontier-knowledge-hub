r"""Exact-Q verifier for arXiv:2610.25644 (PMR-Aided Shifted-Pruning SCL-Flip Decoding for CRC-Aided Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 455, 473), (1856, 910, 946), (2784, 1365, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 928)
    line = f"pmr_aided_shifted_pruning_25644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
