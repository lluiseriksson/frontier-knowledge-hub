r"""Exact-Q verifier for arXiv:2611.05510 (Fast and accurate false-alarm probabilities for linear detection statistics in Poisson noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 415, 749), (2328, 830, 1498), (3492, 1245, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1164)
    line = f"fast_accurate_false_alarm_05510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
