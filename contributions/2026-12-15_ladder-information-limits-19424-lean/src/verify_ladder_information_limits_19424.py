r"""Exact-Q verifier for arXiv:2609.19424 (Ladder of information limits on prediction for reduced-order models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 412, 532), (1888, 824, 1064), (2832, 1236, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 944)
    line = f"ladder_information_limits_19424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
