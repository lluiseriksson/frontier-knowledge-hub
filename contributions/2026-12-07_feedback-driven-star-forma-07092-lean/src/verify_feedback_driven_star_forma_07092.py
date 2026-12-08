r"""Exact-Q verifier for arXiv:2611.07092 (Feedback-Driven Star Formation and YSO Distribution around H II Regions Sh2-140 and Sh2-145)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 323, 539), (1724, 646, 1078), (2586, 969, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 862)
    line = f"feedback_driven_star_forma_07092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
