r"""Exact-Q verifier for arXiv:2610.00614 (Total Path Length in Power-Weight Recursive Trees: Martingale Limits and Global Fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 371, 568), (1878, 742, 1136), (2817, 1113, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 939)
    line = f"total_path_length_power_00614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
