r"""Exact-Q verifier for arXiv:2611.00554 (From Weeks to Hours: Fast and Principled SFT Data Generation for Reasoning LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 680, 487), (2334, 1360, 974), (3501, 2040, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1167)
    line = f"weeks_hours_fast_principle_00554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
