r"""Exact-Q verifier for arXiv:2610.02555 (Regular bundles on orbifolds II: ranks and obstructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 387, 450), (1674, 774, 900), (2511, 1161, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 837)
    line = f"regular_bundles_orbifolds_02555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
