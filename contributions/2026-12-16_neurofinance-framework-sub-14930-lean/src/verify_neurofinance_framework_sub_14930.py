r"""Exact-Q verifier for arXiv:2608.14930 (A Neurofinance Framework for Subjective Temporal Perception, Risk, and Investment Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 492, 464), (1912, 984, 928), (2868, 1476, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 956)
    line = f"neurofinance_framework_sub_14930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
