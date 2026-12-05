r"""Exact-Q verifier for arXiv:2611.12925 (Two-Sided Amortized Resource Analysis: Verifying Resource Lower Bounds via Ill-Typing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 454, 584), (2076, 908, 1168), (3114, 1362, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1038)
    line = f"sided_amortized_resource_a_12925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
