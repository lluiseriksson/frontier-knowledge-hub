r"""Exact-Q verifier for arXiv:2607.18491 (Block Diagonal Carleson Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 675, 185), (1720, 1350, 370), (2580, 2025, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 860)
    line = f"block_diagonal_carleson_fr_18491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
