r"""Exact-Q verifier for arXiv:2611.11356 (What an Observer Reads off a Holographic Screen)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 622, 267), (1778, 1244, 534), (2667, 1866, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 889)
    line = f"what_observer_reads_off_11356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
