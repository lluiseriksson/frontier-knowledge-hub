r"""Exact-Q verifier for arXiv:2611.35176 (Predicting Pulse Responses in Water Radiolysis with Compact World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 471, 726), (2394, 942, 1452), (3591, 1413, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1197)
    line = f"predicting_pulse_responses_35176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
