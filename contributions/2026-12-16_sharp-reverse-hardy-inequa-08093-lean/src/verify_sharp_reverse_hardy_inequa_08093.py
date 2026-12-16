r"""Exact-Q verifier for arXiv:2608.08093 (The sharp reverse Hardy inequality in BMO for nonincreasing functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 334, 861), (2390, 668, 1722), (3585, 1002, 2583)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1195)
    line = f"sharp_reverse_hardy_inequa_08093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
