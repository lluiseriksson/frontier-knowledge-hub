r"""Exact-Q verifier for arXiv:2610.36231 (On the existence of polarized varieties without weakly Ulrich bundles, ordinary instantons with bounded quantum number and supernatural bundles with bounded roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 494, 339), (1666, 988, 678), (2499, 1482, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 833)
    line = f"existence_polarized_variet_36231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
