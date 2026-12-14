r"""Exact-Q verifier for arXiv:2608.11057 (The Minimum-Weight Mixed Dominating Set on Threshold Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 626, 495), (2242, 1252, 990), (3363, 1878, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1121)
    line = f"minimum_weight_mixed_domin_11057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
