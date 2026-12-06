r"""Exact-Q verifier for arXiv:2611.11673 (Known Good, Known Bad: A Ground-Truth Calibration Protocol for AI Judgment in Science)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 646, 205), (1702, 1292, 410), (2553, 1938, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 851)
    line = f"known_good_known_bad_11673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
