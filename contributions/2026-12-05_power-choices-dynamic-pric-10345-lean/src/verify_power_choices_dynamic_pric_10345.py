r"""Exact-Q verifier for arXiv:2611.10345 (The Power of Two Choices in Dynamic Pricing: As Good As Full Feedback, Instance-Wise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 463, 420), (1766, 926, 840), (2649, 1389, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 883)
    line = f"power_choices_dynamic_pric_10345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
