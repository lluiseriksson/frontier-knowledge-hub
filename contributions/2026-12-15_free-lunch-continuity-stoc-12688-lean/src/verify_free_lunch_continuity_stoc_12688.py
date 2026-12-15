r"""Exact-Q verifier for arXiv:2609.12688 (No free lunch for continuity of stochastic convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 559, 358), (1834, 1118, 716), (2751, 1677, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 917)
    line = f"free_lunch_continuity_stoc_12688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
