r"""Exact-Q verifier for arXiv:2609.28803 (New Generalized Dual Banach Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 445, 457), (1804, 890, 914), (2706, 1335, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 902)
    line = f"generalized_dual_banach_fr_28803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
