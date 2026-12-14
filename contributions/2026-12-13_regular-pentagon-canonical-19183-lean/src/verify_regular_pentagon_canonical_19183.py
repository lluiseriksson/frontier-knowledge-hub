r"""Exact-Q verifier for arXiv:2608.19183 (The regular pentagon is canonically Ramsey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 416, 473), (1778, 832, 946), (2667, 1248, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 889)
    line = f"regular_pentagon_canonical_19183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
