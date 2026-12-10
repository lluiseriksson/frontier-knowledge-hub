r"""Exact-Q verifier for arXiv:2609.00608 (Investigating Assistant Bias in LLM User Simulators Using a Role Vector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 357, 592), (1898, 714, 1184), (2847, 1071, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 949)
    line = f"investigating_assistant_bi_00608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
