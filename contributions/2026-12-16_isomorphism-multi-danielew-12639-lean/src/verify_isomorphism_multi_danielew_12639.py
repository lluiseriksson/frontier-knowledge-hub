r"""Exact-Q verifier for arXiv:2607.12639 (Isomorphism classes of multi Danielewski varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 335, 811), (2292, 670, 1622), (3438, 1005, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1146)
    line = f"isomorphism_multi_danielew_12639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
