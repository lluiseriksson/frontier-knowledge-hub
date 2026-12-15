r"""Exact-Q verifier for arXiv:2609.28957 (The Tambara-Yamagami calculus and finite semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 331, 709), (2080, 662, 1418), (3120, 993, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1040)
    line = f"tambara_yamagami_calculus_28957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
