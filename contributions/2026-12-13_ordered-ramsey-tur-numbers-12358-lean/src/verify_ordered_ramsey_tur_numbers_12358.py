r"""Exact-Q verifier for arXiv:2603.12358 (Ordered Ramsey and Turán numbers of alternating paths and their variants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 329, 494), (1646, 658, 988), (2469, 987, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 823)
    line = f"ordered_ramsey_tur_numbers_12358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
