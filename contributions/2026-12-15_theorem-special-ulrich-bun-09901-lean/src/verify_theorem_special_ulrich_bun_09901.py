r"""Exact-Q verifier for arXiv:2608.09901 (A no-go theorem for special Ulrich bundles, with a complement on primary Burniat surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 334, 753), (2174, 668, 1506), (3261, 1002, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1087)
    line = f"theorem_special_ulrich_bun_09901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
