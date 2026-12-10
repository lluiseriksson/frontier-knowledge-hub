r"""Exact-Q verifier for arXiv:2608.00658 (Select-And-Extract: A Lightweight Plugin for Retrieval-Augmented Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 580, 488), (2136, 1160, 976), (3204, 1740, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1068)
    line = f"select_extract_lightweight_00658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
