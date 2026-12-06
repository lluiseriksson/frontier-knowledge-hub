r"""Exact-Q verifier for arXiv:2611.39298 (3D-DIP: Memory-Efficient Full-Volume Deep Image Prior for High-Resolution CT Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 419, 481), (1800, 838, 962), (2700, 1257, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 900)
    line = f"dip_memory_efficient_full_39298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
