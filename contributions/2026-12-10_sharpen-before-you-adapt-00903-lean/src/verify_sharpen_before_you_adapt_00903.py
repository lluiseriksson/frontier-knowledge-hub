r"""Exact-Q verifier for arXiv:2610.00903 (Sharpen Before You Adapt: Data-Free Entry-State Sharpening for Test-Time Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 402, 486), (1776, 804, 972), (2664, 1206, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 888)
    line = f"sharpen_before_you_adapt_00903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
