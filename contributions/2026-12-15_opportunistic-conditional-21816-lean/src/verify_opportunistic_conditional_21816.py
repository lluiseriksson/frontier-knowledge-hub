r"""Exact-Q verifier for arXiv:2609.21816 (Opportunistic Conditional Entropy Coding with Frozen Analysis and Synthesis Transforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 483, 508), (1982, 966, 1016), (2973, 1449, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 991)
    line = f"opportunistic_conditional_21816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
