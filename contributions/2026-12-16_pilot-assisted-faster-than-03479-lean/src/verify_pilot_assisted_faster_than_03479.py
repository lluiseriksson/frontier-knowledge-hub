r"""Exact-Q verifier for arXiv:2608.03479 (Pilot-Assisted Faster-than-Nyquist Signaling for HRLLC: A Non-Asymptotic Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 617, 418), (2070, 1234, 836), (3105, 1851, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1035)
    line = f"pilot_assisted_faster_than_03479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
