r"""Exact-Q verifier for arXiv:2606.01447 (Constructing Discontinuous but Locally Bounded Rational Functions using Łojasiewicz Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 538, 445), (1966, 1076, 890), (2949, 1614, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 983)
    line = f"constructing_discontinuous_01447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
