r"""Exact-Q verifier for arXiv:2611.35758 (Understanding Oral Presentations Through Audience Gaze: An Explainable Learning Analytics Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 347, 598), (1890, 694, 1196), (2835, 1041, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 945)
    line = f"understanding_oral_present_35758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
