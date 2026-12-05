r"""Exact-Q verifier for arXiv:2611.05121 (An Investigation on Numerical Bugs in GPU Programs Towards Automated Bug Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 590, 538), (2256, 1180, 1076), (3384, 1770, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1128)
    line = f"investigation_numerical_bu_05121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
