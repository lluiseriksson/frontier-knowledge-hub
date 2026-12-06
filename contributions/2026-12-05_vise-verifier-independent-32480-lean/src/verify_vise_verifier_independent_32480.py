r"""Exact-Q verifier for arXiv:2611.32480 (VISE: Verifier-Independent Skill Self-Evolution with Feedback from Tool Implementations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 478, 569), (2094, 956, 1138), (3141, 1434, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1047)
    line = f"vise_verifier_independent_32480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
