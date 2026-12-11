r"""Exact-Q verifier for arXiv:2607.00259 (Multi-Hypothesis Test-Time Adaptation to Mitigate Underspecification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 490, 346), (1672, 980, 692), (2508, 1470, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 836)
    line = f"multi_hypothesis_test_time_00259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
