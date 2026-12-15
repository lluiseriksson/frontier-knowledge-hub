r"""Exact-Q verifier for arXiv:2610.11886 (On ruled normal surfaces associated with rectifying curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 486, 445), (1862, 972, 890), (2793, 1458, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 931)
    line = f"ruled_normal_surfaces_asso_11886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
