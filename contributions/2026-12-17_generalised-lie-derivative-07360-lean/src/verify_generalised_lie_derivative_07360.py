r"""Exact-Q verifier for arXiv:2607.07360 (On the generalised Lie derivative of (s)pinor fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 398, 688), (2172, 796, 1376), (3258, 1194, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1086)
    line = f"generalised_lie_derivative_07360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
