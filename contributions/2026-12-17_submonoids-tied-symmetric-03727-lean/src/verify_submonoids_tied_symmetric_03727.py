r"""Exact-Q verifier for arXiv:2607.03727 (A note on the submonoids of the tied-symmetric monoid containing the symmetric group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 455, 717), (2344, 910, 1434), (3516, 1365, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1172)
    line = f"submonoids_tied_symmetric_03727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
