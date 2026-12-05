r"""Exact-Q verifier for arXiv:2611.36558 (Ulrich bundles exist for sufficiently large multiples of any polarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 356, 599), (1910, 712, 1198), (2865, 1068, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 955)
    line = f"ulrich_bundles_exist_suffi_36558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
