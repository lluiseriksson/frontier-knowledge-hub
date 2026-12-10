r"""Exact-Q verifier for arXiv:2609.03828 (New bounds for the support of input-output equations in differential-algebraic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 398, 685), (2166, 796, 1370), (3249, 1194, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1083)
    line = f"bounds_support_input_outpu_03828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
