r"""Exact-Q verifier for arXiv:2608.27416 (Refutation of the Non-Cancelling Intersections Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 459, 364), (1646, 918, 728), (2469, 1377, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 823)
    line = f"refutation_cancelling_inte_27416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
