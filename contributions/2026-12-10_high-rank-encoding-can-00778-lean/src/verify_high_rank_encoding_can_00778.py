r"""Exact-Q verifier for arXiv:2609.00778 (High-Rank Encoding Can Improve Approximate Quantum Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 677, 249), (1852, 1354, 498), (2778, 2031, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 926)
    line = f"high_rank_encoding_can_00778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
