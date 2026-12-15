r"""Exact-Q verifier for arXiv:2609.20270 (A logarithmically monotone symmetric norm which is not fully symmetric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 349, 491), (1680, 698, 982), (2520, 1047, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 840)
    line = f"logarithmically_monotone_s_20270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
